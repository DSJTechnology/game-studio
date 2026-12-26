"""Exercise the catalog and package fetcher without any network or model downloads."""

import hashlib
import io
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

with patch.object(sys, "path", [str(Path(__file__).resolve().parents[1] / "scripts"), *sys.path]):
    import simready


SHA = "b" * 40
TREE = simready.API + "/tree/" + SHA
INFO = {"sha": SHA, "cardData": {"license": "cc-by-4.0"}}
CRATE = {"type": "directory", "path": "storage_crate_wooden_a01"}
NAME = CRATE["path"]
USD = "scene/root.usd"


def response(value, link=None):
    r = io.BytesIO(json.dumps(value).encode())
    r.headers = {"Link": f'<{link}>; rel="next"'} if link else {}
    return r


def package():
    payload = b"sample data"
    digest = hashlib.sha256(payload).hexdigest()
    bom = {"items": [{"relative_path": USD, "size": len(payload), "hash": {"sha256": digest}}]}
    files = {simready.MANIFEST: b'{"license":"CC-BY-4.0"}',
             simready.LICENSE: b"Attribution 4.0 International",
             simready.ROOTS: json.dumps({"entries": [USD]}).encode(),
             simready.BOM: json.dumps(bom).encode(),
             USD: payload}
    rows = [{"path": NAME + "/" + name, "size": len(body), "type": "file"}
            for name, body in files.items()]
    rows[-1]["lfs"] = {"oid": digest}
    return rows, files


class SimReadyTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.path = self.root / "simready.json"
        mock = patch.object(simready, "urlopen", side_effect=AssertionError("Unexpected network"))
        self.network = mock.start()
        self.addCleanup(mock.stop)

    def test_pinned_pages_and_local_search(self):
        nxt = TREE + "?cursor=next"
        self.network.side_effect = [
            response(INFO),
            response([CRATE, {"type": "file", "path": "README.md"}], nxt),
            response([CRATE, {"type": "directory", "path": "storage_crate_wooden_b01"}]),
        ]
        self.assertEqual(simready.index(self.path)["count"], 2)
        self.assertEqual([call.args[0] for call in self.network.call_args_list][1:], [TREE, nxt])
        result = simready.search(self.path, ["WOODEN crate"], 1)
        self.assertEqual(result["matches"], 2)
        self.assertEqual(result["license"], "CC-BY-4.0")
        self.assertEqual(result["results"], [
            {"path": CRATE["path"], "url": f"{simready.SOURCE}/tree/{SHA}/{CRATE['path']}"}
        ])
        self.assertEqual(simready.search(self.path, ["dragon"], 2)["results"], [])
        self.assertEqual(self.network.call_count, 3)

    def test_failed_refresh_keeps_cache(self):
        self.path.write_text("previous", encoding="utf-8")
        for link in (TREE, TREE + "?cursor=more", "https://example.org/other"):
            self.network.side_effect = [response(INFO), response([CRATE], link), OSError()]
            with self.assertRaises((OSError, ValueError)):
                simready.index(self.path)
            self.assertEqual(self.path.read_text(encoding="utf-8"), "previous")

    def test_license_change_blocks_refresh(self):
        self.network.side_effect = [response({"sha": SHA, "cardData": {"license": "other"}})]
        with self.assertRaisesRegex(ValueError, "license"):
            simready.index(self.path)
        self.assertFalse(self.path.exists())

    def test_offline_search_and_codex_home(self):
        with self.assertRaisesRegex(ValueError, "index"):
            simready.search(self.path, ["crate"], 3)
        path = self.root / "game-studio-library" / "simready.json"
        self.network.side_effect = [response(INFO), response([CRATE])]
        simready.index(path)
        with patch.dict(os.environ, CODEX_HOME=str(self.root)), \
                patch.object(sys, "argv", ["simready.py", "search", "wooden", "crate"]), \
                patch("sys.stdout", new_callable=io.StringIO) as output:
            simready.main()
            self.assertEqual(json.loads(output.getvalue())["matches"], 1)
        self.assertEqual(self.network.call_count, 2)

    def prepare_fetch(self, responses):
        self.path.write_text(json.dumps({**simready.NOTICE, "revision": SHA, "count": 1,
                                         "paths": [NAME]}), encoding="utf-8")
        self.network.reset_mock()
        self.network.side_effect = responses
        return self.root / "new"

    def test_fetch_one_pinned_directory(self):
        rows, files = package()
        page2 = f"{TREE}/{NAME}?recursive=true&cursor=more"
        dest = self.prepare_fetch([response(rows[:2], page2), response(rows[2:]),
                                   *map(io.BytesIO, files.values())])
        result = simready.fetch(self.path, NAME, dest, 1)
        self.assertEqual(result["root_usds"], [USD])
        self.assertEqual(result["bytes"], sum(map(len, files.values())))
        for key in files:
            self.assertEqual((dest / key).read_bytes(), files[key])
        self.assertEqual([call.args[0] for call in self.network.call_args_list],
                         [f"{TREE}/{NAME}?recursive=true", page2] +
                         [f"{simready.SOURCE}/resolve/{SHA}/{NAME}/{key}" for key in files])
        with self.assertRaisesRegex(ValueError, "new destination"):
            simready.fetch(self.path, NAME, dest, 1)

    def test_fetch_refuses_unknown_name_and_large_or_invalid_package(self):
        dest = self.prepare_fetch([])
        with self.assertRaises(ValueError):
            simready.fetch(self.path, "../other", dest, 1)
        self.network.assert_not_called()
        rows, _ = package()
        for bad in ({"size": 1_000_001}, {"path": NAME + "/../escape"}, {"path": "other/file"},
                    {"path": NAME + "/aux.txt"}, {"type": "symlink"}):
            dest = self.prepare_fetch([response(rows[:-1] + [{**rows[-1], **bad}])])
            with self.assertRaises(ValueError):
                simready.fetch(self.path, NAME, dest, 1)
            self.assertEqual(self.network.call_count, 1)
            self.assertFalse(dest.exists())

    def test_fetch_requires_license_and_complete_metadata_before_payload(self):
        rows, files = package()
        for incomplete in (rows[1:], rows[:1] + rows[2:], rows[:2] + rows[3:], rows[:-1]):
            dest = self.prepare_fetch([response(incomplete), *map(io.BytesIO, files.values())])
            with self.assertRaises(ValueError):
                simready.fetch(self.path, NAME, dest, 1)
            self.assertFalse(dest.exists())
        dest = self.prepare_fetch([response(rows), io.BytesIO(b'{"license":"CC-BY-3.0"}')])
        with self.assertRaisesRegex(ValueError, "license"):
            simready.fetch(self.path, NAME, dest, 1)
        self.assertEqual(self.network.call_count, 2)

    def test_failed_transfer_leaves_no_staging_or_destination(self):
        rows, files = package()
        for failure in (io.BytesIO(b"short"), io.BytesIO(b"extra data! ..."),
                        io.BytesIO(b"wrong bytes"), OSError("offline")):
            dest = self.prepare_fetch([response(rows), *map(io.BytesIO, list(files.values())[:-1]), failure])
            with self.assertRaises((ValueError, OSError)):
                simready.fetch(self.path, NAME, dest, 1)
            self.assertEqual(list(self.root.iterdir()), [self.path])

    def test_rejects_untrusted_redirect_and_incomplete_pagination(self):
        with self.assertRaises(ValueError):
            simready.HubRedirect().redirect_request(None, None, 302, "", {}, "https://example.org")
        rows, _ = package()
        r = response(rows)
        r.headers["Link"] = 'invalid; rel="next"'
        dest = self.prepare_fetch([r])
        with self.assertRaisesRegex(ValueError, "pagination"):
            simready.fetch(self.path, NAME, dest, 1)
        self.assertFalse(dest.exists())


if __name__ == "__main__":
    unittest.main()
