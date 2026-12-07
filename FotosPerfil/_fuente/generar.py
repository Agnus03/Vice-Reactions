#!/usr/bin/env python3
"""Identidad visual de Vice Reactions.

Genera los SVG editables (Illustrator, Inkscape, Photoshop) en FotosPerfil/_fuente/svg/
y los PNG/JPG listos para subir en FotosPerfil/<red>/. Renderiza con Microsoft Edge (headless)
y escala con ffmpeg.

Uso (desde la carpeta Videos):  python FotosPerfil/_fuente/generar.py
Tipografías: Brush Script MT y Bahnschrift (vienen con Windows y Office).
Todo es vector y procedimental (semilla fija): mismo resultado en cada ejecución.
"""
import glob
import math
import os
import random
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE.parent
SVG_DIR = HERE / "svg"
EDGE = Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe")

SCRIPT = "'Brush Script MT','Segoe Script',cursive"
BLOCK = "font-family:Bahnschrift,'Arial Narrow',sans-serif;font-weight:700;font-stretch:75%"
TAG = "font-family:Bahnschrift,'Arial Narrow',sans-serif;font-weight:600;font-stretch:87.5%"
INK = "#0c0319"


def n(x):
    return f"{x:.1f}"


# ---------------------------------------------------------------- definiciones comunes
def defs(W, H, horizon, s):
    return f'''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="{n(horizon)}" gradientUnits="userSpaceOnUse">
 <stop offset="0" stop-color="#07021a"/><stop offset=".30" stop-color="#1b0836"/>
 <stop offset=".56" stop-color="#4a1360"/><stop offset=".76" stop-color="#9c246f"/>
 <stop offset=".91" stop-color="#ff586e"/><stop offset="1" stop-color="#ffa86b"/></linearGradient>
<linearGradient id="sun" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#fff3a0"/><stop offset=".42" stop-color="#ffc24f"/>
 <stop offset=".74" stop-color="#ff7a59"/><stop offset="1" stop-color="#ff3d7f"/></linearGradient>
<radialGradient id="sunglow"><stop offset="0" stop-color="#ff8a7a" stop-opacity=".55"/>
 <stop offset=".45" stop-color="#ff2a6d" stop-opacity=".2"/><stop offset="1" stop-color="#ff2a6d" stop-opacity="0"/></radialGradient>
<linearGradient id="sea" x1="0" y1="{n(horizon)}" x2="0" y2="{n(H)}" gradientUnits="userSpaceOnUse">
 <stop offset="0" stop-color="#3a0f4f"/><stop offset=".3" stop-color="#190733"/><stop offset="1" stop-color="#06021a"/></linearGradient>
<linearGradient id="vice" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#ffe3f4"/><stop offset=".36" stop-color="#ff74b8"/>
 <stop offset=".68" stop-color="#ff2a8a"/><stop offset="1" stop-color="#b0126c"/></linearGradient>
<linearGradient id="react" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#ffffff"/><stop offset=".55" stop-color="#c4faff"/><stop offset="1" stop-color="#36e2f0"/></linearGradient>
<radialGradient id="vig" cx=".5" cy=".5" r=".75"><stop offset=".58" stop-color="#000" stop-opacity="0"/>
 <stop offset="1" stop-color="#04010d" stop-opacity=".62"/></radialGradient>
<filter id="grain" x="0" y="0" width="100%" height="100%">
 <feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" stitchTiles="stitch"/>
 <feColorMatrix type="matrix" values=".33 .33 .33 0 0 .33 .33 .33 0 0 .33 .33 .33 0 0 0 0 0 0 1"/></filter>
<filter id="b1" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="{n(2 * s)}"/></filter>
<filter id="b2" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="{n(7 * s)}"/></filter>
<filter id="b3" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="{n(24 * s)}"/></filter>
</defs>'''


# ---------------------------------------------------------------- cielo, sol, ciudad, mar
def sky(W, horizon, s, rng):
    out = [f'<rect width="{W}" height="{n(horizon + 2)}" fill="url(#sky)"/>']
    for _ in range(int(W * horizon / 7000)):
        y = horizon * 0.6 * rng.random() ** 1.7
        o = rng.uniform(0.25, 0.9) * (1 - y / (horizon * 0.62))
        out.append(f'<circle cx="{n(rng.uniform(0, W))}" cy="{n(y)}" r="{n(rng.uniform(0.5, 1.5) * s)}" '
                   f'fill="#fff" opacity="{o:.2f}"/>')
    for _ in range(max(4, int(W / 260))):  # nubes alargadas iluminadas desde abajo
        cy = horizon * rng.uniform(0.48, 0.86)
        col = rng.choice(["#ff7a9a", "#ffb27a", "#c43c8a", "#ff5f86"])
        out.append(f'<ellipse cx="{n(rng.uniform(0, W))}" cy="{n(cy)}" rx="{n(rng.uniform(140, 420) * s)}" '
                   f'ry="{n(rng.uniform(5, 13) * s)}" fill="{col}" opacity="{rng.uniform(.16, .36):.2f}" filter="url(#b2)"/>')
    return out


def sun(cx, cy, r):
    bands = []
    y, k = cy - r * 0.06, 0
    while y < cy + r:
        g = r * (0.016 + 0.011 * k)
        bands.append(f'<rect x="{n(cx - r - 2)}" y="{n(y)}" width="{n(2 * r + 4)}" height="{n(g)}" fill="#000"/>')
        y += g + r * max(0.045, 0.15 - 0.017 * k)
        k += 1
    return [f'<circle cx="{n(cx)}" cy="{n(cy)}" r="{n(r * 2.5)}" fill="url(#sunglow)"/>',
            f'<mask id="sunm" maskUnits="userSpaceOnUse" x="{n(cx - r - 4)}" y="{n(cy - r - 4)}" '
            f'width="{n(2 * r + 8)}" height="{n(2 * r + 8)}"><rect x="{n(cx - r - 4)}" y="{n(cy - r - 4)}" '
            f'width="{n(2 * r + 8)}" height="{n(2 * r + 8)}" fill="#fff"/>{"".join(bands)}</mask>',
            f'<circle cx="{n(cx)}" cy="{n(cy)}" r="{n(r)}" fill="url(#sun)" mask="url(#sunm)"/>']


def skyline(x0, x1, base, s, rng, hmax, clusters, color, windows, opacity=1.0):
    def env(x):
        return max(0.22, max(math.exp(-((x - c) / sp) ** 2) for c, sp in clusters))

    body, lights = [], []
    x = x0
    while x < x1:
        w = rng.uniform(16, 50) * s
        h = hmax * env(x + w / 2) * rng.uniform(0.45, 1.0)
        top = base - h
        body.append(f'<rect x="{n(x)}" y="{n(top)}" width="{n(w)}" height="{n(h + 2)}"/>')
        if rng.random() < 0.3 and w > 24 * s:  # remate escalonado art déco
            h2 = h * rng.uniform(0.06, 0.14)
            body.append(f'<rect x="{n(x + w * .18)}" y="{n(top - h2)}" width="{n(w * .64)}" height="{n(h2 + 1)}"/>')
            top -= h2
            if rng.random() < 0.5:
                h3 = h2 * 0.8
                body.append(f'<rect x="{n(x + w * .36)}" y="{n(top - h3)}" width="{n(w * .28)}" height="{n(h3 + 1)}"/>')
                top -= h3
        if rng.random() < 0.18:
            body.append(f'<rect x="{n(x + w / 2 - .8 * s)}" y="{n(top - h * .2)}" width="{n(1.6 * s)}" height="{n(h * .2)}"/>')
        if windows:
            yy = base - h + 6 * s
            while yy < base - 5 * s:
                xx = x + 3 * s
                while xx < x + w - 4 * s:
                    if rng.random() < 0.15:
                        c = rng.choice(["#ffd27a", "#ffd27a", "#ff7ab6", "#7af3ff"])
                        lights.append(f'<rect x="{n(xx)}" y="{n(yy)}" width="{n(2.3 * s)}" height="{n(3.1 * s)}" fill="{c}"/>')
                    xx += 6 * s
                yy += 7.5 * s
            if rng.random() < 0.1:  # rótulo de neón en la azotea
                c = rng.choice(["#ff2a8a", "#36e2f0"])
                sign = f'<rect x="{n(x + w * .12)}" y="{n(base - h + 3 * s)}" width="{n(w * .76)}" height="{n(2.4 * s)}" fill="{c}"/>'
                lights.append(sign)
                lights.append(sign.replace("/>", ' filter="url(#b1)"/>'))
        x += w + rng.uniform(-5, 2) * s
    return [f'<g fill="{color}" opacity="{opacity}">{"".join(body)}</g>',
            f'<g opacity=".8">{"".join(lights)}</g>']


def ocean(W, H, horizon, cx, r, s, rng):
    out = [f'<rect y="{n(horizon)}" width="{W}" height="{n(H - horizon)}" fill="url(#sea)"/>']
    refl = []
    y = horizon + 2 * s
    while y < H:
        t = (y - horizon) / (H - horizon)
        w = r * 2 * (0.95 - 0.55 * t) * rng.uniform(0.5, 1.05)
        h = (1.3 + 5 * t) * s
        col = "#ffd36b" if t < 0.12 else "#ff8a5c" if t < 0.35 else "#ff3d7f"
        o = max(0.06, (0.9 - 0.85 * t) * rng.uniform(0.6, 1))
        refl.append(f'<rect x="{n(cx - w / 2 + rng.uniform(-.06, .06) * r)}" y="{n(y)}" width="{n(w)}" '
                    f'height="{n(h)}" rx="{n(h / 2)}" fill="{col}" opacity="{o:.2f}"/>')
        y += h + (2 + 9 * t) * s * rng.uniform(0.7, 1.3)
    out.append(f'<g>{"".join(refl)}</g>')
    sp = []
    for _ in range(int(W / 10)):
        yy = horizon + (H - horizon) * rng.random() ** 1.6
        sp.append(f'<rect x="{n(rng.uniform(0, W))}" y="{n(yy)}" width="{n(rng.uniform(6, 38) * s)}" '
                  f'height="{n(1.2 * s)}" fill="#ff86b8" opacity="{rng.uniform(.08, .3):.2f}"/>')
    out.append(f'<g>{"".join(sp)}</g>')
    city = []  # reflejo de las luces de la ciudad
    for _ in range(int(W / 14)):
        x = rng.uniform(0, W)
        if abs(x - cx) < r * 0.9:
            continue
        city.append(f'<rect x="{n(x)}" y="{n(horizon + 2 * s)}" width="{n(1.6 * s)}" height="{n(rng.uniform(12, 70) * s)}" '
                    f'fill="{rng.choice(["#ffd27a", "#ff7ab6", "#7af3ff"])}" opacity="{rng.uniform(.12, .35):.2f}"/>')
    out.append(f'<g filter="url(#b1)">{"".join(city)}</g>')
    out.append(f'<rect y="{n(horizon - 1.2 * s)}" width="{W}" height="{n(2.4 * s)}" fill="#ffb4a0" opacity=".85"/>')
    out.append(f'<rect y="{n(horizon - 3 * s)}" width="{W}" height="{n(6 * s)}" fill="#ff3d7f" opacity=".7" filter="url(#b2)"/>')
    return out


# ---------------------------------------------------------------- palmeras
def palm(xb, yb, ht, lean, rng, rim_dx=0.0, rim_col="#ff3d7f"):
    """Silueta de palmera: tronco curvo con anillos y 9–12 hojas con foliolos. ht = altura en px."""
    tx, ty = xb + lean * ht, yb - ht
    c1x, c1y = xb + lean * ht * 0.1 + rng.uniform(-0.05, 0.05) * ht, yb - ht * 0.55
    w0, w1 = ht * 0.052, ht * 0.026
    left, right = [], []
    for i in range(61):
        t = i / 60
        px = (1 - t) ** 2 * xb + 2 * (1 - t) * t * c1x + t * t * tx
        py = (1 - t) ** 2 * yb + 2 * (1 - t) * t * c1y + t * t * ty
        dx = 2 * (1 - t) * (c1x - xb) + 2 * t * (tx - c1x)
        dy = 2 * (1 - t) * (c1y - yb) + 2 * t * (ty - c1y)
        ln = math.hypot(dx, dy)
        nx, ny = -dy / ln, dx / ln
        w = (w0 + (w1 - w0) * t) * (1 + 0.07 * (math.sin(t * 95) > 0.55)) / 2
        left.append((px + nx * w, py + ny * w))
        right.append((px - nx * w, py - ny * w))
    pts = left + right[::-1]
    shapes = ["<path d=\"M" + " L".join(f"{n(a)} {n(b)}" for a, b in pts) + 'Z"/>']

    nf = rng.randint(11, 14)
    for k in range(nf):
        deg = -38 + 256 * (k + rng.uniform(-0.3, 0.3)) / (nf - 1)
        if 62 < deg < 118:  # sin hojas tiesas hacia arriba: se abren a los lados como un paraguas
            deg = 62 - rng.uniform(0, 8) if deg < 90 else 118 + rng.uniform(0, 8)
        a = math.radians(deg)
        up = max(0.0, math.sin(a))
        lf = ht * rng.uniform(0.34, 0.46) * (1 - 0.3 * up)
        d = (math.cos(a), -math.sin(a))
        side = 1 if math.cos(a) > 0 else -1
        droop = lf * (0.3 + 0.6 * abs(math.cos(a)))
        p0 = (tx, ty)
        # las hojas de arriba se arquean hacia un lado y caen; las laterales cuelgan
        p2 = (tx + d[0] * lf + side * lf * 0.35 * up, ty + d[1] * lf * (1 - 0.45 * up) + droop)
        p1 = (tx + d[0] * lf * 0.5, ty + d[1] * lf * 0.5 - lf * 0.24)
        shapes.append(f'<path d="M{n(p0[0])} {n(p0[1])} Q{n(p1[0])} {n(p1[1])} {n(p2[0])} {n(p2[1])}" '
                      f'fill="none" stroke-width="{n(lf * .022)}" stroke-linecap="round"/>')
        m = 28
        for j in range(m):
            u = 0.14 + 0.84 * j / (m - 1)
            px = (1 - u) ** 2 * p0[0] + 2 * (1 - u) * u * p1[0] + u * u * p2[0]
            py = (1 - u) ** 2 * p0[1] + 2 * (1 - u) * u * p1[1] + u * u * p2[1]
            gx = 2 * (1 - u) * (p1[0] - p0[0]) + 2 * u * (p2[0] - p1[0])
            gy = 2 * (1 - u) * (p1[1] - p0[1]) + 2 * u * (p2[1] - p1[1])
            gl = math.hypot(gx, gy)
            gx, gy = gx / gl, gy / gl
            nx, ny = -gy, gx
            ll = lf * 0.34 * math.sin(math.pi * min(1.0, u * 1.06)) ** 0.5 * (1 - 0.3 * u)
            bw = lf * 0.016
            for sd in (1, -1):
                ang = math.radians(40 + rng.uniform(-8, 8))
                vx = gx * math.cos(ang) + nx * sd * math.sin(ang)
                vy = gy * math.cos(ang) + ny * sd * math.sin(ang) + 0.72
                vl = math.hypot(vx, vy)
                if vy / vl < -0.35:  # foliolos tiesos hacia arriba = "pelos" en la copa: fuera
                    continue
                tipx, tipy = px + vx / vl * ll, py + vy / vl * ll
                cx, cy = (px + tipx) / 2, (py + tipy) / 2 + ll * 0.18
                shapes.append(f'<path d="M{n(px + gx * bw)} {n(py + gy * bw)} Q{n(cx)} {n(cy)} {n(tipx)} {n(tipy)} '
                              f'Q{n(cx)} {n(cy)} {n(px - gx * bw)} {n(py - gy * bw)}Z"/>')
    for _ in range(rng.randint(3, 5)):
        shapes.append(f'<circle cx="{n(tx + rng.uniform(-.028, .028) * ht)}" cy="{n(ty + rng.uniform(.008, .03) * ht)}" '
                      f'r="{n(ht * .016)}"/>')
    inner = "".join(shapes)
    out = []
    if rim_dx:
        out.append(f'<g fill="{rim_col}" stroke="{rim_col}" opacity=".4" transform="translate({n(rim_dx)} {n(-abs(rim_dx) * .6)})">{inner}</g>')
    out.append(f'<g fill="{INK}" stroke="{INK}">{inner}</g>')
    return out


# ---------------------------------------------------------------- logotipo
def wordmark(cx, base, size, uid, tagline=None, glow=True):
    vs = f"font-family:{SCRIPT};font-size:{n(size)}px"
    rs = size * 0.22
    rst = f"{BLOCK};font-size:{n(rs)}px"
    tl = size * 1.18  # ancho fijo de REACTIONS
    ry = base + size * 0.3
    t = f'x="{n(cx)}" y="{n(base)}" text-anchor="middle" style="{vs}"'
    tr = f'x="{n(cx)}" y="{n(ry)}" text-anchor="middle" textLength="{n(tl)}" lengthAdjust="spacing" style="{rst}"'
    out = [f'<filter id="wg{uid}" x="-30%" y="-60%" width="160%" height="220%"><feGaussianBlur stdDeviation="{n(size * .055)}"/></filter>',
           f'<filter id="rg{uid}" x="-30%" y="-80%" width="160%" height="260%"><feGaussianBlur stdDeviation="{n(rs * .18)}"/></filter>']
    if glow:
        out.append(f'<text {t} fill="#ff2a8a" opacity=".8" filter="url(#wg{uid})">Vice</text>')
    for k in range(6, 0, -1):  # extrusión
        out.append(f'<text {t} fill="#1a0533" transform="translate({n(k * size * .006)} {n(k * size * .008)})">Vice</text>')
    out.append(f'<text {t} fill="none" stroke="#12042a" stroke-width="{n(size * .06)}" stroke-linejoin="round">Vice</text>')
    out.append(f'<text {t} fill="url(#vice)">Vice</text>')
    out.append(f'<text {t} fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="{n(size * .006)}">Vice</text>')
    # REACTIONS con líneas de neón a los lados
    lw, gap = size * 0.3, size * 0.06
    ly = ry - rs * 0.38
    for x in (cx - tl / 2 - gap - lw, cx + tl / 2 + gap):
        bar = f'<rect x="{n(x)}" y="{n(ly)}" width="{n(lw)}" height="{n(rs * .075)}" rx="{n(rs * .04)}" fill="#36e2f0"/>'
        out.append(bar.replace("/>", f' filter="url(#rg{uid})"/>'))
        out.append(bar)
    if glow:
        out.append(f'<text {tr} fill="#36e2f0" opacity=".9" filter="url(#rg{uid})">REACTIONS</text>')
    out.append(f'<text {tr} fill="none" stroke="#12042a" stroke-width="{n(rs * .2)}" stroke-linejoin="round">REACTIONS</text>')
    out.append(f'<text {tr} fill="url(#react)">REACTIONS</text>')
    if tagline:
        ts = size * 0.085
        tt = f'x="{n(cx)}" y="{n(ry + size * .2)}" text-anchor="middle" style="{TAG};font-size:{n(ts)}px;letter-spacing:{n(ts * .32)}px"'
        out.append(f'<text {tt} fill="none" stroke="#12042a" stroke-width="{n(ts * .28)}" stroke-linejoin="round" opacity=".85">{tagline}</text>')
        out.append(f'<text {tt} fill="#ffe8f3">{tagline}</text>')
    return out


def finish(W, H, grain=0.11):
    return [f'<rect width="{W}" height="{H}" fill="url(#vig)"/>',
            f'<rect width="{W}" height="{H}" filter="url(#grain)" opacity="{grain}" style="mix-blend-mode:overlay"/>']


def svg(W, H, parts):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
            + "\n".join(parts) + "</svg>")


def scene(W, H, horizon, sun_c, s, seed, city, palms):
    rng = random.Random(seed)
    cx, cy, r = sun_c
    p = [defs(W, H, horizon, s)]
    p += sky(W, horizon, s, rng)
    p += sun(cx, cy, r)
    hmax, clusters = city
    p += skyline(-20, W + 20, horizon, s * 0.85, rng, hmax * 0.8, clusters, "#3c1157", False, 0.9)
    p += skyline(-20, W + 20, horizon, s, rng, hmax, [(c + 60 * s, sp) for c, sp in clusters], "#160630", True)
    p += ocean(W, H, horizon, cx, r, s, rng)
    for args in palms:
        p += palm(*args[:4], rng, rim_dx=args[4] if len(args) > 4 else 0)
    return p


# ---------------------------------------------------------------- piezas
TAGLINE = "LAS REACCIONES MÁS ÉPICAS DE GTA 6"


def perfil(clip=False):
    W = H = 1080
    p = scene(W, H, 770, (540, 500, 345), 1.0, 7,
              (150, [(250, 110), (830, 130)]),
              [(205, 1150, 640, -0.16, 4), (900, 1160, 600, 0.13, -4)])
    p += wordmark(540, 612, 365, "p")
    p += finish(W, H)
    if clip:
        p = [f'<clipPath id="cc"><circle cx="540" cy="540" r="540"/></clipPath><g clip-path="url(#cc)">'] + p + ["</g>"]
    return W, H, p


def banner_yt():
    W, H = 2560, 1440
    p = scene(W, H, 922, (1280, 700, 345), 1.25, 11,
              (175, [(720, 160), (1880, 190)]),
              [(150, 1560, 1120, 0.1, 5), (430, 1500, 820, -0.08, 5),
               (2420, 1560, 1100, -0.1, -5), (2150, 1520, 800, 0.07, -5)])
    p += wordmark(1280, 752, 280, "b", TAGLINE)  # zona segura de YouTube: 1546x423 centrada (y 508–931)
    p += finish(W, H)
    return W, H, p


def portada_fb():
    W, H = 1640, 624
    p = scene(W, H, 500, (820, 330, 210), 0.8, 23,
              (110, [(420, 110), (1240, 120)]),
              [(70, 760, 640, 0.12, 3), (250, 720, 470, -0.08, 3),
               (1580, 760, 640, -0.12, -3), (1400, 720, 460, 0.08, -3)])
    p += wordmark(820, 345, 185, "f", TAGLINE)
    p += finish(W, H)
    return W, H, p


def logo():
    W, H = 2000, 1000
    p = [defs(W, H, H, 1.0)] + wordmark(1000, 560, 560, "l")
    return W, H, p


ICONS = {
    "npc": ("#36e2f0", '<circle cx="540" cy="870" r="78"/>'
                       '<path d="M385 1120 Q385 985 540 985 Q695 985 695 1120"/>'),
    "glitches": ("#ff2a8a", '<path d="M585 745 L455 985 L540 985 L495 1175 L640 915 L552 915 L600 745 Z"/>'),
    "radio": ("#ffc24f", '<rect x="370" y="885" width="340" height="200" rx="26"/>'
                         '<path d="M425 885 V830 H655 V885"/><circle cx="452" cy="990" r="50"/>'
                         '<circle cx="628" cy="990" r="50"/><path d="M515 925 H565"/>'),
    "misiones": ("#ff74b8", None),
    "top": ("#ffe27a", '<path d="M385 1085 L365 860 L463 950 L540 815 L617 950 L715 860 L695 1085 Z"/>'
                       '<path d="M395 1135 H685"/>'),
}


def star(cx, cy, r):
    pts = []
    for i in range(10):
        a = math.radians(-90 + 36 * i)
        rr = r if i % 2 == 0 else r * 0.45
        pts.append(f"{n(cx + rr * math.cos(a))} {n(cy + rr * math.sin(a))}")
    return '<path d="M' + " L".join(pts) + 'Z"/>'


def destacada(name):
    W, H = 1080, 1920
    col, icon = ICONS[name]
    if icon is None:
        icon = star(540, 975, 190)
    p = [defs(W, H, H, 1.5), f'<rect width="{W}" height="{H}" fill="url(#sky)"/>']
    p += sun(540, 1780, 260)
    p.append('<circle cx="540" cy="960" r="400" fill="#12052a" opacity=".92"/>')
    ring = f'<circle cx="540" cy="960" r="400" fill="none" stroke="{col}" stroke-width="10"/>'
    p += [ring.replace("/>", ' filter="url(#b2)"/>'), ring]
    g = f'fill="none" stroke="{col}" stroke-width="30" stroke-linecap="round" stroke-linejoin="round"'
    if name == "glitches":  # separación RGB
        p.append(f'<g fill="none" stroke="#36e2f0" stroke-width="30" stroke-linejoin="round" opacity=".85" transform="translate(-14 6)">{icon}</g>')
    p.append(f'<g {g} filter="url(#b2)" opacity=".9">{icon}</g>')
    p.append(f'<g {g}>{icon}</g>')
    p += finish(W, H, 0.09)
    return W, H, p


# ---------------------------------------------------------------- render
def ffmpeg_bin():
    f = shutil.which("ffmpeg")
    if f:
        return f
    hits = glob.glob(os.path.expandvars(r"%LOCALAPPDATA%\Microsoft\WinGet\Packages\Gyan.FFmpeg*\ffmpeg-*\bin\ffmpeg.exe"))
    if not hits:
        sys.exit("No encuentro ffmpeg")
    return hits[0]


def render(name, W, H, parts, profile_dir):
    SVG_DIR.mkdir(parents=True, exist_ok=True)
    svg_path = SVG_DIR / f"{name}.svg"
    svg_path.write_text(svg(W, H, parts), encoding="utf-8")
    png = SVG_DIR / f"{name}.png"
    png.unlink(missing_ok=True)
    # un perfil de Edge nuevo por render: si se reutiliza, Edge pasa la orden a la instancia anterior y no captura
    cmd = [str(EDGE), "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
           "--no-first-run", "--default-background-color=00000000", f"--user-data-dir={Path(profile_dir) / name}",
           f"--window-size={W},{H}", f"--screenshot={png}", svg_path.as_uri()]
    subprocess.run(cmd, check=True, capture_output=True, timeout=180)
    # msedge.exe vuelve enseguida y la captura llega unos segundos después: esperar a que el archivo se estabilice
    last, t0 = -1, time.time()
    while time.time() - t0 < 90:
        size = png.stat().st_size if png.exists() else -1
        if size > 0 and size == last:
            break
        last = size
        time.sleep(1.0)
    else:
        sys.exit(f"[error] Edge no generó {png}")
    print(f"[ok] {svg_path.name} -> {png.name}")
    return png


def convert(ff, src, dst, size=None, jpg=False):
    dst.parent.mkdir(parents=True, exist_ok=True)
    vf = ["-vf", f"scale={size}:{size}:flags=lanczos"] if size else []
    q = ["-q:v", "2"] if jpg else []
    subprocess.run([ff, "-y", "-v", "error", "-i", str(src), *vf, *q, str(dst)], check=True)
    print(f"     {dst.relative_to(OUT)}  ({dst.stat().st_size / 1e6:.2f} MB)")


def main():
    if not EDGE.exists():
        sys.exit(f"No encuentro Microsoft Edge en {EDGE}")
    ff = ffmpeg_bin()
    only = set(sys.argv[1:])
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as prof:
        jobs = {
            "perfil": lambda: perfil(),
            "perfil_circular": lambda: perfil(clip=True),
            "banner_youtube": banner_yt,
            "portada_facebook": portada_fb,
            "logo": logo,
            **{f"destacada_{k}": (lambda k=k: destacada(k)) for k in ICONS},
        }
        pngs = {}
        for name, fn in jobs.items():
            if only and name not in only:
                continue
            pngs[name] = render(name, *fn(), prof)

    if "perfil" in pngs:
        convert(ff, pngs["perfil"], OUT / "youtube" / "perfil_800x800.png", 800)
        convert(ff, pngs["perfil"], OUT / "icono_app_1024x1024.png", 1024)  # icono de las apps de Meta y TikTok
        for red in ("tiktok", "instagram", "facebook"):
            convert(ff, pngs["perfil"], OUT / red / "perfil_1080x1080.png")
    if "perfil_circular" in pngs:
        convert(ff, pngs["perfil_circular"], OUT / "youtube" / "marca_agua_150x150.png", 150)
    if "banner_youtube" in pngs:
        convert(ff, pngs["banner_youtube"], OUT / "youtube" / "banner_2560x1440.jpg", jpg=True)
    if "portada_facebook" in pngs:
        convert(ff, pngs["portada_facebook"], OUT / "facebook" / "portada_1640x624.jpg", jpg=True)
    if "logo" in pngs:
        convert(ff, pngs["logo"], OUT / "logo_vice_reactions.png")
    for k in ICONS:
        if f"destacada_{k}" in pngs:
            convert(ff, pngs[f"destacada_{k}"], OUT / "instagram" / "destacadas" / f"{k}.png")


if __name__ == "__main__":
    main()
