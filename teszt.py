#!/usr/bin/env python3
"""
M - mini m (raycaster) w konsoli. Tylko biblioteka standardowa.

Sterowanie:
  W / S  lub strzałki góra/dół   - naprzód / do tyłu
  A / D  lub strzałki lewo/prawo - obrót
  Q / E                          - krok w lewo / w prawo (strafe)
  SPACJA lub F                   - strzał
  R                              - restart (po wygranej/przegranej)
  ESC lub X                      - wyjście

Windows: pip install windows-curses
Uruchomienie: python3 termdoom.py   (najlepiej w dużym oknie terminala)
"""
import curses
import math
import os
import random
import time

LEVEL = [
    "########################",
    "#......#...............#",
    "#......#.......#####...#",
    "#..............#...#...#",
    "#......#########...#...#",
    "#..........#.......#...#",
    "#####.####.#...#####...#",
    "#..........#...........#",
    "#.....##...#######.#####",
    "#.....##...............#",
    "#..........#####.......#",
    "####.#######...#...##..#",
    "#..........#...#...##..#",
    "#..........#...........#",
    "#......................#",
    "########################",
]
MAP_H = len(LEVEL)
MAP_W = len(LEVEL[0])
assert all(len(r) == MAP_W for r in LEVEL)

FOV = math.radians(66)
TAN = math.tan(FOV / 2)
WALL_RAMP = "@%#*+=-:."

ENEMY_ART = [
    "  ,^,  ",
    " (o_o) ",
    "/|###|\\",
    " |###| ",
    " /   \\ ",
]
ENEMY_POS = [(18.5, 13.5), (8.5, 9.5), (20.5, 9.5), (15.5, 1.5),
             (3.5, 3.5), (21.5, 4.5), (13.5, 7.5)]

GUN = ["  |  ", " _|_ ", "/___\\"]
GUN_FIRE = [" \\|/ ", "--*--", " _|_ ", "/___\\"]

# kody kolorów (mapowane na atrybuty curses w main)
C_NONE, C_W1, C_W2, C_W3, C_FLOOR, C_ENEMY, C_FLASH, C_HUD, C_GUN, C_MAP, C_FIRE, C_HURT = range(12)

HOLD = 0.15  # jak długo klawisz uznajemy za wciśnięty po ostatnim zdarzeniu


class Enemy:
    def __init__(self, x, y):
        self.x, self.y = x, y
        self.hp = 4
        self.alive = True
        self.awake = False
        self.cool = random.uniform(0.5, 1.5)
        self.flash = 0.0


class Game:
    def __init__(self):
        self.px, self.py, self.a = 2.5, 14.5, -math.pi / 2
        self.hp, self.ammo, self.kills = 100, 45, 0
        self.enemies = [Enemy(x, y) for x, y in ENEMY_POS]
        self.state = "play"
        self.shoot_t = 0.0
        self.shoot_cd = 0.0
        self.hurt_t = 0.0
        self.msg, self.msg_t = "Znajdź i zlikwiduj wszystkich!", 3.0

    # ---------- pomocnicze ----------
    @staticmethod
    def wall(x, y):
        xi, yi = int(x), int(y)
        if xi < 0 or yi < 0 or xi >= MAP_W or yi >= MAP_H:
            return True
        return LEVEL[yi][xi] == "#"

    def say(self, text, t=1.5):
        self.msg, self.msg_t = text, t

    def move(self, mx, my, r=0.22):
        if mx:
            nx = self.px + mx
            if not self.wall(nx + math.copysign(r, mx), self.py):
                self.px = nx
        if my:
            ny = self.py + my
            if not self.wall(self.px, ny + math.copysign(r, my)):
                self.py = ny

    def los(self, x0, y0, x1, y1):
        d = math.hypot(x1 - x0, y1 - y0)
        n = int(d / 0.2) + 1
        for i in range(1, n):
            t = i / n
            if self.wall(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t):
                return False
        return True

    def cast(self, rdx, rdy):
        """DDA. Zwraca (odległość prostopadła, strona trafionej ściany)."""
        mx, my = int(self.px), int(self.py)
        ddx = abs(1.0 / rdx) if rdx else 1e30
        ddy = abs(1.0 / rdy) if rdy else 1e30
        if rdx < 0:
            sx, sdx = -1, (self.px - mx) * ddx
        else:
            sx, sdx = 1, (mx + 1.0 - self.px) * ddx
        if rdy < 0:
            sy, sdy = -1, (self.py - my) * ddy
        else:
            sy, sdy = 1, (my + 1.0 - self.py) * ddy
        side = 0
        while True:
            if sdx < sdy:
                sdx += ddx
                mx += sx
                side = 0
            else:
                sdy += ddy
                my += sy
                side = 1
            if LEVEL[my][mx] == "#":
                break
        return (sdx - ddx if side == 0 else sdy - ddy), side

    def to_camera(self, ex, ey):
        """Przelicza pozycję świata na (boczna, głębokość) względem gracza."""
        dx, dy = math.cos(self.a), math.sin(self.a)
        plx, ply = -dy * TAN, dx * TAN
        sx, sy = ex - self.px, ey - self.py
        inv = 1.0 / (plx * dy - dx * ply)
        return inv * (dy * sx - dx * sy), inv * (-ply * sx + plx * sy)

    # ---------- logika ----------
    def shoot(self):
        if self.shoot_cd > 0 or self.state != "play":
            return
        if self.ammo <= 0:
            self.say("Brak amunicji!")
            self.shoot_cd = 0.3
            return
        self.ammo -= 1
        self.shoot_t, self.shoot_cd = 0.08, 0.28
        for e in self.enemies:  # strzał budzi wrogów
            if e.alive and self.los(self.px, self.py, e.x, e.y):
                e.awake = True
        wall_d, _ = self.cast(math.cos(self.a), math.sin(self.a))
        best, best_d = None, 1e9
        for e in self.enemies:
            if not e.alive:
                continue
            tx, ty = self.to_camera(e.x, e.y)
            if 0.3 < ty < wall_d and abs(tx) < 0.35 and ty < best_d:
                best, best_d = e, ty
        if best:
            best.hp -= random.randint(1, 3)
            best.flash, best.awake = 0.15, True
            if best.hp <= 0:
                best.alive = False
                self.kills += 1
                self.say("Zabity!")
            else:
                self.say("Trafiony!", 0.6)

    def update(self, dt, held, now):
        self.shoot_t = max(0.0, self.shoot_t - dt)
        self.shoot_cd = max(0.0, self.shoot_cd - dt)
        self.hurt_t = max(0.0, self.hurt_t - dt)
        self.msg_t = max(0.0, self.msg_t - dt)
        if self.state != "play":
            return

        act = {k for k, t in held.items() if t > now}
        if "l" in act:
            self.a -= 2.4 * dt
        if "r" in act:
            self.a += 2.4 * dt
        self.a %= 2 * math.pi
        dx, dy = math.cos(self.a), math.sin(self.a)
        sp = 3.2 * dt
        fx = fy = 0.0
        if "f" in act:
            fx += dx * sp
            fy += dy * sp
        if "b" in act:
            fx -= dx * sp
            fy -= dy * sp
        if "sl" in act:
            fx += dy * sp * 0.8
            fy -= dx * sp * 0.8
        if "sr" in act:
            fx -= dy * sp * 0.8
            fy += dx * sp * 0.8
        self.move(fx, fy)
        if "fire" in act:
            self.shoot()

        for e in self.enemies:
            if not e.alive:
                continue
            e.flash = max(0.0, e.flash - dt)
            e.cool -= dt
            d = math.hypot(self.px - e.x, self.py - e.y)
            seen = d < 9 and self.los(e.x, e.y, self.px, self.py)
            if seen:
                e.awake = True
            if not e.awake:
                continue
            if d > 1.0:
                vx, vy = (self.px - e.x) / d * 1.3 * dt, (self.py - e.y) / d * 1.3 * dt
                if not self.wall(e.x + vx + math.copysign(0.25, vx), e.y):
                    e.x += vx
                if not self.wall(e.x, e.y + vy + math.copysign(0.25, vy)):
                    e.y += vy
            if seen and d < 8 and e.cool <= 0:
                e.cool = random.uniform(1.2, 2.0)
                if random.random() < (0.8 if d < 1.5 else 0.4):
                    self.hp -= random.randint(3, 8)
                    self.hurt_t = 0.25
                    self.say("Oberwałeś!", 0.5)
        if self.hp <= 0:
            self.hp, self.state = 0, "dead"
        elif self.kills == len(self.enemies):
            self.state = "win"

    # ---------- rendering ----------
    def render(self, W, H):
        ch = [[" "] * W for _ in range(H)]
        at = [[C_NONE] * W for _ in range(H)]
        half = H / 2.0
        dx, dy = math.cos(self.a), math.sin(self.a)
        plx, ply = -dy * TAN, dx * TAN

        floor_ch = {}
        for y in range(int(half) + 1, H):
            fd = H / max(2.0 * y - H, 0.5)
            floor_ch[y] = ":" if fd < 1.6 else ("." if fd < 3.5 else " ")

        zbuf = [0.0] * W
        nramp = len(WALL_RAMP)
        for x in range(W):
            cam = 2.0 * x / W - 1.0
            d, side = self.cast(dx + plx * cam, dy + ply * cam)
            zbuf[x] = d
            lh = H / max(d, 0.01)
            top, bot = int(half - lh / 2), int(half + lh / 2)
            idx = min(nramp - 1, int(d * 0.6) + side)
            wc = WALL_RAMP[idx]
            code = C_W1 if idx < 3 else (C_W2 if idx < 6 else C_W3)
            for y in range(max(0, top), min(H, bot + 1)):
                ch[y][x] = wc
                at[y][x] = code
            for y in range(max(bot + 1, 0), H):
                ch[y][x] = floor_ch.get(y, " ")
                at[y][x] = C_FLOOR

        # sprity wrogów (od najdalszego)
        vis = []
        for e in self.enemies:
            if e.alive:
                tx, ty = self.to_camera(e.x, e.y)
                if ty > 0.25:
                    vis.append((ty, tx, e))
        vis.sort(key=lambda v: -v[0])
        for ty, tx, e in vis:
            scr = int(W / 2.0 * (1 + tx / ty))
            sh = max(2, int(H / ty * 0.7))
            sw = max(3, int(W / (2 * TAN * ty) * 0.5))
            floor_y = int(half + H / ty / 2)
            top = floor_y - sh
            left = scr - sw // 2
            code = C_FLASH if e.flash > 0 else C_ENEMY
            for cx in range(left, left + sw + 1):
                if 0 <= cx < W and ty < zbuf[cx]:
                    col = min(6, int((cx - left) / max(1, sw) * 7))
                    for y in range(max(0, top), min(H, floor_y)):
                        row = min(4, int((y - top) / max(1, sh) * 5))
                        c = ENEMY_ART[row][col]
                        if c != " ":
                            ch[y][cx], at[y][cx] = c, code

        # broń
        gun = GUN_FIRE if self.shoot_t > 0 else GUN
        gx = W // 2 - 2
        gy = H - 1 - len(gun)
        for i, line in enumerate(gun):
            for j, c in enumerate(line):
                x, y = gx + j, gy + i
                if c != " " and 0 <= x < W and 0 <= y < H:
                    ch[y][x] = c
                    at[y][x] = C_FIRE if (self.shoot_t > 0 and i < 2) else C_GUN
        if W > 4 and H > 4:
            ch[H // 2][W // 2], at[H // 2][W // 2] = "+", C_HUD

        # minimapa
        if W >= MAP_W + 4 and H >= MAP_H + 4:
            for my in range(MAP_H):
                for mx in range(MAP_W):
                    ch[my][mx] = "#" if LEVEL[my][mx] == "#" else " "
                    at[my][mx] = C_MAP
            for e in self.enemies:
                if e.alive:
                    ch[int(e.y)][int(e.x)], at[int(e.y)][int(e.x)] = "e", C_ENEMY
            arrow = ">v<^"[int((self.a % (2 * math.pi)) / (math.pi / 2) + 0.5) % 4]
            ch[int(self.py)][int(self.px)] = arrow
            at[int(self.py)][int(self.px)] = C_HUD

        # HUD
        left_n = len(self.enemies) - self.kills
        hud = f" HP:{self.hp:3d}  AMMO:{self.ammo:3d}  WROGOWIE:{left_n} "
        self._put(ch, at, 0, H - 1, hud.ljust(W), C_HURT if self.hurt_t > 0 else C_HUD)
        if self.msg_t > 0:
            self._put(ch, at, max(0, W // 2 - len(self.msg) // 2), H // 4, self.msg, C_FIRE)
        if self.state == "dead":
            self._center(ch, at, W, H, " NIE ŻYJESZ!  R - restart, ESC - wyjście ", C_HURT)
        elif self.state == "win":
            self._center(ch, at, W, H, " ZWYCIĘSTWO!  R - jeszcze raz, ESC - wyjście ", C_FIRE)
        return ch, at

    @staticmethod
    def _put(ch, at, x, y, s, code):
        for i, c in enumerate(s):
            if 0 <= x + i < len(ch[0]) and 0 <= y < len(ch):
                ch[y][x + i], at[y][x + i] = c, code

    def _center(self, ch, at, W, H, s, code):
        self._put(ch, at, max(0, W // 2 - len(s) // 2), H // 2, s, code)


def main(stdscr):
    curses.curs_set(0)
    stdscr.nodelay(True)
    stdscr.keypad(True)
    attrs = [curses.A_NORMAL] * 12
    if curses.has_colors():
        curses.start_color()
        try:
            curses.use_default_colors()
            bg = -1
        except curses.error:
            bg = curses.COLOR_BLACK
        pairs = {
            C_W1: (curses.COLOR_WHITE, curses.A_BOLD),
            C_W2: (curses.COLOR_WHITE, curses.A_NORMAL),
            C_W3: (curses.COLOR_BLUE, curses.A_NORMAL),
            C_FLOOR: (curses.COLOR_YELLOW, curses.A_DIM),
            C_ENEMY: (curses.COLOR_RED, curses.A_BOLD),
            C_FLASH: (curses.COLOR_WHITE, curses.A_BOLD | curses.A_REVERSE),
            C_HUD: (curses.COLOR_YELLOW, curses.A_BOLD),
            C_GUN: (curses.COLOR_WHITE, curses.A_BOLD),
            C_MAP: (curses.COLOR_GREEN, curses.A_NORMAL),
            C_FIRE: (curses.COLOR_YELLOW, curses.A_BOLD),
            C_HURT: (curses.COLOR_RED, curses.A_BOLD | curses.A_REVERSE),
        }
        for code, (fg, extra) in pairs.items():
            curses.init_pair(code, fg, bg)
            attrs[code] = curses.color_pair(code) | extra
    else:
        attrs[C_W1] = curses.A_BOLD
        attrs[C_ENEMY] = curses.A_BOLD
        attrs[C_FLASH] = curses.A_REVERSE
        attrs[C_HURT] = curses.A_REVERSE

    keymap = {
        ord("w"): "f", curses.KEY_UP: "f",
        ord("s"): "b", curses.KEY_DOWN: "b",
        ord("a"): "l", curses.KEY_LEFT: "l",
        ord("d"): "r", curses.KEY_RIGHT: "r",
        ord("q"): "sl", ord("e"): "sr",
        ord(" "): "fire", ord("f"): "fire",
    }
    game = Game()
    held = {}
    last = time.time()
    frame = 1 / 30
    while True:
        now = time.time()
        dt = min(now - last, 0.1)
        last = now
        while True:
            k = stdscr.getch()
            if k == -1:
                break
            if k in (27, ord("x"), ord("X")):
                return
            if k in (ord("r"), ord("R")) and game.state != "play":
                game, held = Game(), {}
                continue
            if 65 <= k <= 90:
                k += 32
            if k in keymap:
                held[keymap[k]] = now + HOLD
        game.update(dt, held, now)

        rows, cols = stdscr.getmaxyx()
        W, H = min(cols - 1, 200), rows
        if W < 20 or H < 8:
            stdscr.erase()
            stdscr.addstr(0, 0, "Za male okno")
            stdscr.refresh()
            time.sleep(0.1)
            continue
        ch, at = game.render(W, H)
        for y in range(H):
            rc, ra = ch[y], at[y]
            x = 0
            while x < W:
                a = ra[x]
                x2 = x
                while x2 < W and ra[x2] == a:
                    x2 += 1
                try:
                    stdscr.addstr(y, x, "".join(rc[x:x2]), attrs[a])
                except curses.error:
                    pass
                x = x2
        stdscr.refresh()
        spent = time.time() - now
        if spent < frame:
            time.sleep(frame - spent)


if __name__ == "__main__":
    os.environ.setdefault("ESCDELAY", "25")
    curses.wrapper(main)
