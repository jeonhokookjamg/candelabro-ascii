#!/usr/bin/env python3
"""Candelabro ASCII animado en la terminal.
Autor: José Ángel Maldonado Guzmán (jeonhokookjamg)
Ejecuta: python3 candelabro.py
"""
import math, os, random, sys, time

W, H = 79, 34
random.seed(7)
STARS = [(random.randrange(W), random.randrange(H)) for _ in range(90)]

def frame(t):
    g = [[" "] * W for _ in range(H)]
    for x, y in STARS:
        if (x + y + int(t * 2)) % 3:
            g[y][x] = "."
    cx = W // 2
    # llamas (parpadean con el tiempo)
    for i, dx in enumerate((-18, 0, 18)):
        fx, fy = cx + dx, 3 + (2 if dx else 0)
        sway = round(math.sin(t * 6 + i * 2.1))
        for dy, row in enumerate(["  *  ", " *** ", "*****", " *** "]):
            for j, ch in enumerate(row):
                if ch == "*":
                    g[fy + dy][fx - 2 + j + (sway if dy < 2 else 0)] = "*"
        # vela
        for y in range(fy + 4, fy + 11):
            for j in range(-2, 3):
                g[y][fx + j] = "|" if abs(j) == 2 else ":"
        g[fy + 4][fx] = "i"
        # plato
        for j in range(-5, 6):
            g[fy + 11][fx + j] = "="
    # brazos del candelabro
    for x in range(cx - 18, cx + 19):
        y = 19 - round(4 * math.cos((x - cx) / 18 * math.pi / 2)) if abs(x - cx) < 18 else 19
        g[y][x] = "~"
    for dx in (-18, 18):
        for y in range(16, 20):
            g[y][cx + dx] = "|"
    # tallo central y base
    for y in range(14, 29):
        g[y][cx - 1] = g[y][cx + 1] = "|"
        g[y][cx] = "#"
    for j in range(-9, 10):
        g[29][cx + j] = "="
    for j in range(-13, 14):
        g[30][cx + j] = "_"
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
