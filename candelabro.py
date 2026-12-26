#!/usr/bin/env python3
"""Candelabro ASCII animado en la terminal.
Autor: José Ángel Maldonado Guzmán (jeonhokookjamg)
Ejecuta: python3 candelabro.py
"""
import math, random, sys, time

W, H = 111, 46
random.seed(11)
STARS = [(random.randrange(W), random.randrange(H)) for _ in range(160)]
SPARKS = [(random.randrange(W), random.randrange(26)) for _ in range(40)]

def put(g, x, y, s):
    for i, ch in enumerate(s):
        if ch != " " and 0 <= x + i < W and 0 <= y < H:
            g[y][x + i] = ch

def flame(g, fx, fy, t, seed):
    sway = round(math.sin(t * 5 + seed) + 0.6 * math.sin(t * 11 + seed * 2))
    rows = [
        "   .   ",
        "  .*.  ",
        " .***. ",
        " .***. ",
        ".*****.",
        " ***** ",
        " .***. ",
        "  ***  ",
    ]
    for dy, row in enumerate(rows):
        put(g, fx - 3 + (sway if dy < 4 else 0), fy + dy, row)
    # halo de luz
    for dy in range(-2, 10):
        for dx in range(-11, 12):
            d = math.hypot(dx / 1.6, dy - 3)
            if 5.5 < d < 7 and g[fy + dy][fx + dx] == " ":
                g[fy + dy][fx + dx] = "'"
    # chispas que suben
    for i in range(6):
        p = (t * 0.35 + i / 6 + seed) % 1
        sx = fx + round(math.sin((p * 6) + seed) * 3)
        sy = fy - round(p * 9)
        if 0 <= sy < H:
            g[sy][sx] = "·" if p > 0.5 else "*"

def candle(g, fx, top, bottom):
    for y in range(top, bottom):
        put(g, fx - 3, y, "|:::::|")
    put(g, fx - 3, top, "|--i--|")
    # cera escurriendo
    for dx, ln in ((-3, 5), (3, 8), (-1, 3)):
        for y in range(top + 1, top + 1 + ln):
            g[y][fx + dx] = ")"
    # plato con borde
    put(g, fx - 8, bottom, "\\_____________/")
    put(g, fx - 6, bottom + 1, "\\___________/")

def frame(t):
    g = [[" "] * W for _ in range(H)]
    for x, y in STARS:
        if (x * 3 + y + int(t * 2)) % 4:
            g[y][x] = "."
    cx = W // 2
    # tres velas: laterales más bajas
    flame(g, cx - 30, 8, t, 1.7);  candle(g, cx - 30, 16, 27)
    flame(g, cx, 2, t, 0.0);       candle(g, cx, 10, 25)
    flame(g, cx + 30, 8, t, 3.4);  candle(g, cx + 30, 16, 27)
    # brazos curvos ornamentales
    for side in (-1, 1):
        for i in range(31):
            x = cx + side * i
            y = 30 - round(4.5 * math.sin(i / 30 * math.pi))
            put(g, x, y, "~")
            if i % 6 == 3:
                put(g, x, y + 1, "o")
        for y in range(28, 31):
            put(g, cx + side * 30 - 1, y, "| |")
    # tallo central con nudos
    for y in range(26, 41):
        put(g, cx - 2, y, "|###|")
    for y in (29, 34, 39):
        put(g, cx - 4, y, "(====)")
    put(g, cx - 5, 41, "/=======\\")
    put(g, cx - 10, 42, "/===================\\")
    put(g, cx - 14, 43, "/===========================\\")
    put(g, cx - 16, 44, "_______________________________")
    return "\n".join("".join(r) for r in g)

if __name__ == "__main__":
    try:
        t0 = time.time()
        while True:
            sys.stdout.write("\033[H\033[2J" + frame(time.time() - t0) + "\n  Candelabro ASCII - jeonhokookjamg\n")
            sys.stdout.flush()
            time.sleep(1 / 12)
    except KeyboardInterrupt:
        pass
