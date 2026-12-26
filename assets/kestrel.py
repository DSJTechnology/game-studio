"""Kestrel, a clockwork post knight. Eight key poses for a sweeping cut."""
from math import atan2, degrees
import sys
from pathlib import Path
import argparse

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from bake_pixel_rig import Pose, bake

COLORS = {
    "k": "#110f23", "b": "#242441", "n": "#374574", "s": "#5778a5",
    "c": "#94c5db", "i": "#d5f6f5", "w": "#fffbed", "a": "#45ffdf",
    "l": "#633450", "o": "#bd6637", "g": "#ffb435", "y": "#ffe784",
    "r": "#972741", "v": "#ed3646", "f": "#ff7352", "t": "#15a9b9",
}

HELM = [
    ".....kkkkkkk.....",
    "...kksscciiikk...",
    "..ksnscciiwwick..",
    ".kbsnscciwwiiick.",
    ".ksnsscciissccck.",
    "kbsnnsscckkkkkkk.",
    "kbnnsckkkggyggggk",
    "kbsckkgyyokkkkkkk",
    "kngygokkkktakkakk",
    "kboyoknbkkawkkwak",
    ".kllknnbkktakkakk",
    ".kbnknnbkkkkkkk.k",
    "..kbnknsbkkkncck.",
    "...kbnnksnsscck..",
    "....kkbnsknssk...",
    "......kkkkkkk....",
]
WING = [
    "kk.........",
    "kykk.......",
    "kgyykk.....",
    ".kggyykk...",
    "..koyyyyk..",
    ".kkkoggokk.",
    "..kgygoyygk",
    "...kkogwygk",
    ".....koggok",
    "......kkkk.",
]
COLLAR = [
    ".kkkkkkkkkkkk..",
    "kffvvvvvfffffkk",
    "kvrrvvvffffvvvk",
    "krrrvvvvrrrvvk.",
    ".kkrrrkkkrrkk..",
    "...kkk...kk....",
]
STREAMER = [
    "kkkkkk.............",
    ".kffvfkkkk...kkkkkk",
    "..kvvvvfffkkkfffvvk",
    ".krvvrrvvvfffvvvvrk",
    "krrkkkrrvvvvrvvrrkk",
    "kk....kkrrrrrrrkk..",
    "........kkkkkkk....",
]
COAT = [
    "....kkkkkk....",
    "...kssnccsk...",
    "..ksnssciisk..",
    "..kbnnsccssk..",
    "..kbbnnnssbk..",
    "..kllloyyolk..",
    "..koologgolk..",
    ".kbnnkkgkknk..",
    ".kbnsskgkbnnk.",
    "kbnsskgokbbnk.",
    "ksskgokk.kkkk.",
    "kkkkkk........",
]
MAIL = [
    ".kkkkkkk.",
    "kggggggok",
    "kywwwwwyk",
    "koywwwyok",
    "kgoyvyogk",
    "kgyvrvygk",
    "koooooolk",
    ".kkkkkkk.",
]
LEG = [
    ".kkk.",
    "kbnsk",
    "kbnsk",
    "kbbnk",
    "klblk",
    "knssk",
    "kbnsk",
    "kbbnk",
    ".kbk.",
    ".kkk.",
]
BOOT = [
    ".kkkkk...",
    "knsccsk..",
    "kbnnnsk..",
    ".kbbbnkk.",
    "kbbbnsssk",
    "kkkkkkkkk",
]
ARM = [
    ".kkkkkkk.",
    "knssnsssk",
    "kbbnnbnnk",
    "kbbbbbbbk",
    ".kkkkkkk.",
]
BRACER = [
    "..kkkkkk.",
    ".knssccsk",
    "kbnnsnsgk",
    "kbbnnnbok",
    ".kkkkkkk.",
]
PAD = [
    "..kkkkk..",
    ".kcciiik.",
    "kscciwick",
    "knssccssk",
    "kogggggok",
    ".klllllk.",
    "..kkkkk..",
]
BLADE = [
    "........kk.................",
    ".......kyk.................",
    ".......kgk..kkkkkkkkkkkkkkk",
    ".kk....kokkkciiiiiiiiiiiiwk",
    "kygkkkkkygkiwwwwwwwwwwwwwk.",
    "kgolbblgygotaaaaaaaaaaatk..",
    ".kkkkkkkokknstttttttttkk...",
    ".......kgk.kkkkkkkkkkk.....",
    ".......kyk.................",
    "........kk.................",
]
FIST = [
    ".kkkk.",
    "kciick",
    "ksccsk",
    "knssnk",
    ".kkkk.",
]

# Hold, hip X/Y, body turn & lean, upper arm, forearm, sword, scarf.
KEYS = [
    (9,  0, -10,   5,   0,  44, -30,  -49,  12),
    (4, -2,  -9, -12,  -7,  15, -35,  -74,  -8),
    (7, -3, -11,   0, -13,   0, -33, -104, -18),
    (2,  1, -11,   0,   4, -28, -38,  -57,  -6),
    (3,  3,  -9,  12,  16, -22, -14,    2,  11),
    (5,  3,  -8,  16,  17,  -3,  -9,   31,  24),
    (4,  2,  -9,  14,   9,  14, -16,   16,  17),
    (5,  0, -10,   7,   4,  27, -23,  -17,   8),
]


def strike(x, y, yaw, lean, upper, lower, cut, wind):
    p = Pose()
    p.joint("root")
    p.joint("hip", "root", (x, y, 0))
    for side, name, depth in ((1, "lead_foot", -4), (-1, "foot", -2)):
        # Fixed sole sockets. Each leg aims from its moving hip at its boot.
        leg = name + "_leg"
        aim = degrees(atan2(x - 4 * side, -3 - y))
        p.joint(leg, "hip", (2 * side, 0, depth), (0, 0, aim))
        p.paint(leg, LEG[:min(10, -y)], (2, 0))
        p.joint(name, "root", (6 * side, 0, depth + 1))
        p.paint(name, BOOT, (3, 5))

    p.joint("chest", "hip", angles=(0, yaw, lean))
    p.paint("chest", COAT, (6, 6))
    p.joint("bag", "chest", (-6, -1, 3))
    p.paint("bag", MAIL, (4, 3))
    p.joint("tail", "hip", (-3 + max(0, lean) * .15, -8, -8), (0, 0, wind))
    p.paint("tail", STREAMER, (17, 3))
    p.joint("collar", "chest", (-1, -8, 5))
    p.paint("collar", COLLAR, (7, 2))
    p.joint("helmet", "chest", (0, -8, 2), (0, -yaw, -lean * .82))
    p.paint("helmet", HELM, (8, 15))
    p.joint("wing", "helmet", (-5, -6, 1))
    p.paint("wing", WING, (8, 7))

    p.joint("shoulder", "chest", (0, -5, 7))
    p.joint("arm", "shoulder", angles=(0, 0, upper))
    p.paint("arm", ARM, (1, 2))
    p.joint("elbow", "arm", (7, 0, 0), (0, 0, lower - upper))
    p.paint("elbow", BRACER, (1, 2))
    p.joint("pauldron", "shoulder", (0, 0, 1))
    p.paint("pauldron", PAD, (4, 3))
    p.joint("hand", "elbow", (7, 0, 0), (0, 0, cut - lower - lean))
    p.paint("hand", BLADE, (5, 5))
    p.joint("tip", "hand", (20.5, -2.5, 0))
    p.joint("glove", "hand", (0, 0, 1))
    p.paint("glove", FIST, (3, 2))
    return p


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", help="New directory for the atlas and interactive preview")
    output = parser.parse_args().output
    frames = [(ticks, strike(*args)) for ticks, *args in KEYS]
    bake(output, COLORS, frames, size=(72, 72), origin=(27, 57), columns=4, preview=True)
