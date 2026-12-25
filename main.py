#!/usr/bin/env python3
# "Paw Prints? What Paw Prints?" — entry for The Cat Clearly Did Not Knock Over That Mug
# (make.fun, Dec 2026). One square picture, drawn entirely by this program
# (Python 3 standard library only): a calm house cat sits beside a freshly
# tipped coffee mug, one paw still raised, eyes looking anywhere but at the
# spill — with a single paw print in the coffee giving the game away.
# Writes a 1024x1024 PNG to /output/entry.png ($MAKEFUN_OUTPUT_DIR/entry.png).
import math
import os
import struct
import zlib
from pathlib import Path

N = 1024
SS = 2                      # supersample factor for smooth edges
M = N * SS
OUTPUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.png"
px = bytearray(M * M * 3)


def C(h):
    return tuple(bytes.fromhex(h))


def put(x, y, col, a=1.0):
    if 0 <= x < M and 0 <= y < M:
        i = (y * M + x) * 3
        if a >= 1.0:
            px[i:i + 3] = bytes(col)
        else:
            for k in range(3):
                px[i + k] = int(px[i + k] * (1 - a) + col[k] * a)


def rect(x0, y0, x1, y1, col, a=1.0):
    for y in range(int(y0 * SS), int(y1 * SS)):
        for x in range(int(x0 * SS), int(x1 * SS)):
            put(x, y, col, a)


def ellipse(cx, cy, rx, ry, col, a=1.0, rot=0.0):
    cr, sr = math.cos(rot), math.sin(rot)
    R = max(rx, ry)
    for y in range(int((cy - R) * SS), int((cy + R) * SS)):
        for x in range(int((cx - R) * SS), int((cx + R) * SS)):
            dx, dy = x / SS - cx, y / SS - cy
            u, v = dx * cr + dy * sr, -dx * sr + dy * cr
            if (u / rx) ** 2 + (v / ry) ** 2 <= 1.0:
                put(x, y, col, a)


def poly(points, col, a=1.0):
    ys = [p[1] for p in points]
    for y in range(int(min(ys) * SS), int(max(ys) * SS)):
        yy = y / SS
        nodes = []
        for i in range(len(points)):
            x1, y1 = points[i]
            x2, y2 = points[(i + 1) % len(points)]
            if (y1 <= yy < y2) or (y2 <= yy < y1):
                nodes.append(x1 + (yy - y1) / (y2 - y1) * (x2 - x1))
        nodes.sort()
        for i in range(0, len(nodes) - 1, 2):
            for x in range(int(nodes[i] * SS), int(nodes[i + 1] * SS)):
                put(x, y, col, a)


def line(x0, y0, x1, y1, w, col, a=1.0):
    steps = int(max(abs(x1 - x0), abs(y1 - y0)) * SS) + 1
    for i in range(steps + 1):
        t = i / steps
        ellipse(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, w, w, col, a)


def arc(cx, cy, r, a0, a1, w, col, a=1.0):
    steps = int(abs(a1 - a0) * r * SS) + 1
    for i in range(steps + 1):
        t = a0 + (a1 - a0) * i / steps
        ellipse(cx + r * math.cos(t), cy + r * math.sin(t), w, w, col, a)


# ---- room: warm wall, window light, wooden table --------------------------
for y in range(N):
    t = y / N
    top, bot = C("f7e3c2"), C("e8c493")
    rect(0, y, N, y + 1, tuple(int(top[k] + (bot[k] - top[k]) * t) for k in range(3)))
rect(90, 80, 430, 470, C("fff6dd"))                    # window
rect(90, 80, 430, 470, C("b5523c"), 0.0)
for x0, y0, x1, y1 in [(90, 80, 430, 98), (90, 452, 430, 470), (90, 80, 108, 470),
                       (412, 80, 430, 470), (251, 80, 269, 470), (90, 266, 430, 284)]:
    rect(x0, y0, x1, y1, C("8c5a2b"))
ellipse(180, 180, 46, 46, C("ffd166"))                 # sun
poly([(430, 470), (1024, 760), (1024, 1024), (300, 1024)], C("ffe9b8"), 0.35)
rect(0, 700, N, N, C("a06a3c"))                        # table
for i in range(6):
    rect(0, 700 + i * 56, N, 706 + i * 56, C("8c5a2b"))
rect(0, 700, N, 716, C("c98d54"))
# hanging picture: a fish, innocently framed
rect(640, 110, 920, 360, C("5b3a24")); rect(662, 132, 898, 338, C("dff3ff"))
ellipse(780, 235, 92, 42, C("5aa7c7"))
poly([(862, 235), (920, 190), (920, 280)], C("3d7ea6"))
ellipse(728, 222, 9, 9, C("10231c"))

# ---- coffee spill (drawn before cat and mug) ------------------------------
ellipse(700, 880, 250, 62, C("4a2c17"))
ellipse(560, 905, 150, 44, C("5b3a24"))
ellipse(845, 858, 120, 36, C("5b3a24"))
ellipse(700, 868, 190, 40, C("6f4525"), 0.8)
ellipse(640, 856, 70, 14, C("a9743f"), 0.7)            # sheen
# one paw print in the spill — the evidence
for dx, dy, r in [(0, 0, 17), (-26, -22, 10), (-9, -30, 10), (10, -30, 10), (26, -20, 10)]:
    ellipse(520 + dx, 918 + dy, r, r * 0.78, C("3a2110"))

# ---- tipped mug ------------------------------------------------------------
# body lying on its side, mouth toward the spill
poly([(742, 742), (902, 782), (884, 884), (724, 844)], C("c0392b"))
poly([(742, 742), (902, 782), (896, 818), (736, 778)], C("e05545"))
ellipse(812, 832, 84, 30, C("8e2a20"), 1.0, 0.24)      # base shadow side
ellipse(733, 793, 30, 56, C("7a1f16"), 1.0, 0.24)     # mouth
ellipse(730, 793, 20, 44, C("3a2110"), 1.0, 0.24)     # coffee inside
arc(905, 795, 52, -1.25, 1.25, 13, C("c0392b"))       # handle
arc(905, 795, 52, -1.25, 1.25, 5, C("e05545"))
ellipse(800, 790, 46, 20, C("fff3b0"), 0.85, 0.24)     # stripe
line(724, 820, 660, 862, 7, C("4a2c17"))               # drip trail
ellipse(648, 868, 16, 9, C("4a2c17"))

# ---- the cat: calm, upright, deeply innocent ------------------------------
FUR, FURD, CREAM, INK = C("f2a541"), C("d97f26"), C("fff1d6"), C("2b2118")
ellipse(380, 930, 235, 42, C("000000"), 0.20)          # shadow
# tail curling around, tip twitching
tail = [(380 + 252 * math.cos(a), 884 + 74 * math.sin(a))
        for a in [i * 0.08 for i in range(4, 36)]]
for (x0, y0), (x1, y1) in zip(tail, tail[1:]):
    line(x0, y0, x1, y1, 27, FUR)
for (x0, y0), (x1, y1) in zip(tail, tail[1:]):
    line(x0, y0 - 8, x1, y1 - 8, 9, FURD, 0.55)
# haunches and body
ellipse(268, 820, 105, 128, FUR)
ellipse(492, 820, 105, 128, FUR)
ellipse(380, 742, 158, 205, FUR)
ellipse(380, 790, 104, 150, CREAM)
for i, y in enumerate((600, 648, 696)):                # back stripes
    arc(380, y + 60, 118 - i * 12, 3.55, 5.85, 9, FURD, 0.75)
# front legs: left planted, right still raised mid-"accident"
ellipse(322, 862, 34, 96, FUR)
ellipse(322, 948, 46, 24, CREAM)
for dx in (-18, 0, 18):
    line(322 + dx, 934, 322 + dx, 956, 3, FURD)
line(448, 800, 560, 716, 37, FURD)                     # raised leg outline
line(448, 800, 560, 716, 30, FUR)                      # raised leg
ellipse(578, 706, 42, 34, CREAM, 1.0, -0.5)            # raised paw
for dx, dy in [(-24, -16), (-4, -24), (16, -18)]:
    ellipse(578 + dx, 706 + dy, 10, 13, C("e8a0a0"))
ellipse(578, 712, 17, 14, C("e8a0a0"))
# head
poly([(268, 452), (300, 322), (372, 420)], FUR)        # ears
poly([(492, 452), (460, 322), (388, 420)], FUR)
poly([(292, 430), (310, 356), (350, 414)], C("e8a0a0"))
poly([(468, 430), (450, 356), (410, 414)], C("e8a0a0"))
ellipse(380, 492, 152, 132, FUR)
ellipse(380, 548, 96, 74, CREAM)
for dx in (-52, 0, 52):                                # forehead stripes
    line(380 + dx, 376, 380 + dx, 424, 8, FURD)
# eyes: wide, round, looking firmly away from the mug (to the left)
for cx in (318, 442):
    ellipse(cx, 488, 34, 40, C("ffffff"))
    ellipse(cx - 15, 482, 17, 26, C("3e7d44"))
    ellipse(cx - 17, 482, 8, 20, INK)
    ellipse(cx - 21, 470, 6, 8, C("ffffff"))
arc(318, 440, 40, 3.6, 5.9, 6, FURD)                   # raised brows
arc(442, 440, 40, 3.6, 5.9, 6, FURD)
poly([(364, 536), (396, 536), (380, 556)], C("d96a7a"))  # nose
arc(362, 556, 20, 0.15, 2.6, 5, INK)                   # small innocent mouth
arc(398, 556, 20, 0.55, 3.0, 5, INK)
for sgn in (-1, 1):                                    # whiskers
    for i, dy in enumerate((-14, 2, 18)):
        line(380 + sgn * 62, 540 + dy, 380 + sgn * 196, 524 + dy * 2.1, 3,
             C("ffffff"), 0.9)
ellipse(272, 548, 30, 18, C("e8a0a0"), 0.45)           # blush
ellipse(488, 548, 30, 18, C("e8a0a0"), 0.45)
# question marks of innocence floating up
for x, y, s in [(618, 420, 1.0), (664, 316, 0.68)]:
    arc(x, y, 26 * s, 3.35, 6.75, 9 * s, C("5b3a24"), 0.85)
    line(x + 24 * s, y + 12 * s, x + 2 * s, y + 30 * s, 9 * s, C("5b3a24"), 0.85)
    ellipse(x, y + 44 * s, 8 * s, 8 * s, C("5b3a24"), 0.85)

# ---- downsample + write PNG ------------------------------------------------
out = bytearray(N * N * 3)
for y in range(N):
    for x in range(N):
        i = (y * N + x) * 3
        for k in range(3):
            out[i + k] = (px[((2 * y) * M + 2 * x) * 3 + k] +
                          px[((2 * y) * M + 2 * x + 1) * 3 + k] +
                          px[((2 * y + 1) * M + 2 * x) * 3 + k] +
                          px[((2 * y + 1) * M + 2 * x + 1) * 3 + k]) // 4
raw = b"".join(b"\x00" + bytes(out[y * N * 3:(y + 1) * N * 3]) for y in range(N))


def chunk(tag, data):
    return (struct.pack(">I", len(data)) + tag + data +
            struct.pack(">I", zlib.crc32(tag + data) & 0xffffffff))


png = (b"\x89PNG\r\n\x1a\n" +
       chunk(b"IHDR", struct.pack(">IIBBBBB", N, N, 8, 2, 0, 0, 0)) +
       chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b""))
OUTPUT.parent.mkdir(parents=True, exist_ok=True)
OUTPUT.write_bytes(png)
print("entry.png written:", len(png), "bytes,", N, "x", N)
