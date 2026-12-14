"""Mini constructor de Lottie: formas, degradados, texto vectorial y animaciones."""
import math
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.basePen import BasePen

ROOT = Path(__file__).resolve().parents[3].as_posix()  # raíz del proyecto
FR, OP, W, H = 60, 240, 491, 425

C = dict(
    primary="#2f6bff", deep="#1a4fe0", light="#7aa2ff", soft="#e8efff", mint="#14d9a4",
    mintdeep="#0ea67c", mintsoft="#dcf8ee", navy="#0a1222", ink="#050b17", muted="#56627a",
    steel="#97a3ba", lt="#c4cddd", amber="#ffb547", amberdeep="#e8901a", ambersoft="#fff3df",
    coral="#ff7a6b", coralsoft="#ffe9e5", white="#ffffff", bg="#f5f7fb", line="#e3e8f2",
)


def rgb(h, a=1):
    h = C.get(h, h).lstrip("#")
    return [round(int(h[i:i + 2], 16) / 255, 4) for i in (0, 2, 4)] + [a]


R = lambda v: round(v, 2)
S = lambda v: {"a": 0, "k": v}

# ---------------------------------------------------------------- fuentes
_fonts = {}


def font(family, wght=None):
    key = (family, wght)
    if key not in _fonts:
        f = TTFont(f"{ROOT}/assets/fonts/{family}.woff2")
        if "fvar" in f:
            f = instancer.instantiateVariableFont(f, {"wght": wght})
        _fonts[key] = (f.getGlyphSet(), f.getBestCmap(), f["head"].unitsPerEm, f["hmtx"])
    return _fonts[key]


class LPen(BasePen):
    def __init__(self, gs, ox, oy, s):
        super().__init__(gs)
        self.ox, self.oy, self.s = ox, oy, s
        self.contours, self.cur = [], None

    def T(self, p):
        return (self.ox + p[0] * self.s, self.oy - p[1] * self.s)

    def _moveTo(self, p):
        self.cur = {"v": [self.T(p)], "i": [(0, 0)], "o": [(0, 0)]}

    def _lineTo(self, p):
        c = self.cur
        c["v"].append(self.T(p)); c["i"].append((0, 0)); c["o"].append((0, 0))

    def _curveToOne(self, p1, p2, p3):
        c = self.cur
        p0 = c["v"][-1]; a = self.T(p1); b = self.T(p2); e = self.T(p3)
        c["o"][-1] = (a[0] - p0[0], a[1] - p0[1])
        c["v"].append(e); c["i"].append((b[0] - e[0], b[1] - e[1])); c["o"].append((0, 0))

    def _closePath(self):
        c = self.cur
        if len(c["v"]) > 1 and abs(c["v"][-1][0] - c["v"][0][0]) < 1e-6 and abs(c["v"][-1][1] - c["v"][0][1]) < 1e-6:
            c["i"][0] = c["i"][-1]
            for k in "vio":
                c[k].pop()
        self.contours.append((c, True))

    def _endPath(self):
        self.contours.append((self.cur, False))


def sh(v, i=None, o=None, closed=True):
    n = len(v)
    i = i or [(0, 0)] * n
    o = o or [(0, 0)] * n
    rp = lambda pts: [[round(x, 1), round(y, 1)] for x, y in pts]
    return {"ty": "sh", "d": 1, "ks": S({"i": rp(i), "o": rp(o), "v": rp(v), "c": closed})}


def text_width(s, family, wght, size, track=0):
    gs, cmap, upm, hmtx = font(family, wght)
    return sum(hmtx[cmap[ord(ch)]][0] * size / upm for ch in s) + track * size * (len(s) - 1)


def text(s, family, wght, size, x, y, color, align="left", op=1, track=0):
    """Texto vectorial. (x, y) es la línea base."""
    gs, cmap, upm, hmtx = font(family, wght)
    sc = size / upm
    width = text_width(s, family, wght, size, track)
    if align == "center":
        x -= width / 2
    elif align == "right":
        x -= width
    items, cx = [], x
    for ch in s:
        name = cmap[ord(ch)]
        pen = LPen(gs, cx, y, sc)
        gs[name].draw(pen)
        for c, closed in pen.contours:
            items.append(sh(c["v"], c["i"], c["o"], closed))
        cx += hmtx[name][0] * sc + track * size
    return group(items + [fill(color, op)], "Texto " + s)


SORA = "sora-variable"
INTER = "inter-variable"
MONO = "jetbrains-mono-500"


def t_sora(s, size, x, y, color, w=700, **k):
    return text(s, SORA, w, size, x, y, color, track=k.pop("track", -0.02), **k)


def t_inter(s, size, x, y, color, w=500, **k):
    return text(s, INTER, w, size, x, y, color, **k)


def t_mono(s, size, x, y, color, **k):
    return text(s, MONO, None, size, x, y, color, **k)


# ---------------------------------------------------------------- formas
def TR(p=(0, 0), a=(0, 0), s=(100, 100), r=0, o=100):
    return {"ty": "tr", "p": S(list(p)), "a": S(list(a)), "s": S(list(s)), "r": S(r), "o": S(o), "sk": S(0), "sa": S(0)}


def paint_order(items):
    """Lottie pinta el primer elemento encima: se escribe de atrás hacia delante y se invierte aquí."""
    if items and all(it.get("ty") == "gr" for it in items):
        return list(reversed(items))
    return items


def group(items, nm="Grupo", **tr):
    return {"ty": "gr", "nm": nm, "it": paint_order(items) + [TR(**tr)]}


def rect(x, y, w, h, r=0):
    return {"ty": "rc", "d": 1, "p": S([R(x + w / 2), R(y + h / 2)]), "s": S([R(w), R(h)]), "r": S(r)}


def ellipse(cx, cy, w, h=None):
    return {"ty": "el", "d": 1, "p": S([R(cx), R(cy)]), "s": S([R(w), R(h if h is not None else w)])}


def star(cx, cy, r, points=5):
    return {"ty": "sr", "sy": 1, "d": 1, "pt": S(points), "p": S([cx, cy]), "r": S(0),
            "ir": S(R(r * 0.46)), "is": S(0), "or": S(r), "os": S(0)}


def fill(color, op=1):
    return {"ty": "fl", "c": S(rgb(color)), "o": S(op * 100), "r": 1}


def stroke(color, w, op=1, dash=None):
    st = {"ty": "st", "c": S(rgb(color)), "o": S(op * 100), "w": S(w), "lc": 2, "lj": 2, "ml": 4}
    if dash:
        st["d"] = [{"n": "d", "nm": "dash", "v": S(dash[0])}, {"n": "g", "nm": "gap", "v": S(dash[1])},
                   {"n": "o", "nm": "offset", "v": S(0)}]
    return st


def _stops(stops):
    cols, alps = [], []
    for pos, col, a in stops:
        c = rgb(col)
        cols += [pos, c[0], c[1], c[2]]
        alps += [pos, a]
    return {"p": len(stops), "k": S(cols + alps)}


def lgrad(p1, p2, stops, op=1):
    return {"ty": "gf", "o": S(op * 100), "r": 1, "s": S(list(p1)), "e": S(list(p2)), "t": 1,
            "g": _stops(stops), "h": S(0), "a": S(0)}


def rgrad(center, edge, stops, op=1):
    g = lgrad(center, edge, stops, op)
    g["t"] = 2
    return g


def trim(e=100, s=0, offset=0):
    return {"ty": "tm", "s": s if isinstance(s, dict) else S(s), "e": e if isinstance(e, dict) else S(e),
            "o": S(offset), "m": 1}


def rrect_path(x, y, w, h, r):
    k = 0.5523 * r
    v = [(x + r, y), (x + w - r, y), (x + w, y + r), (x + w, y + h - r), (x + w - r, y + h), (x + r, y + h),
         (x, y + h - r), (x, y + r)]
    i = [(-k, 0), (0, 0), (0, -k), (0, 0), (k, 0), (0, 0), (0, k), (0, 0)]
    o = [(0, 0), (k, 0), (0, 0), (0, k), (0, 0), (-k, 0), (0, 0), (0, -k)]
    return v, i, o


def soft_shadow(x, y, w, h, r, color="deep", op=1):
    """Sombra suave con capas de forma (el efecto de sombra de Lottie se recorta en un rectángulo)."""
    out = []
    for spread, dy, a in [(1, 3, 0.05), (4, 6, 0.035), (8, 10, 0.022), (13, 14, 0.012)]:
        out.append(group([rect(x - spread, y - spread + dy, w + spread * 2, h + spread * 2, r + spread), fill(color, a * op)], "Sombra"))
    return out


def mask_rrect(x, y, w, h, r):
    v, i, o = rrect_path(x, y, w, h, r)
    rp = lambda pts: [[R(a), R(b)] for a, b in pts]
    return {"v": rp(v), "i": rp(i), "o": rp(o), "c": True}


def smooth(points, tension=1 / 6):
    """Curva suave (Catmull-Rom) que pasa por los puntos."""
    v, i, o = [], [], []
    n = len(points)
    for k, p in enumerate(points):
        p0 = points[max(k - 1, 0)]
        p2 = points[min(k + 1, n - 1)]
        dx, dy = (p2[0] - p0[0]) * tension, (p2[1] - p0[1]) * tension
        v.append(p); i.append((-dx, -dy)); o.append((dx, dy))
    i[0] = (0, 0); o[-1] = (0, 0)
    return v, i, o


def poly(points, closed=False):
    return sh(points, closed=closed)


# ---------------------------------------------------------------- iconos
def icon_check(cx, cy, s, color, w=1.6):
    return group([poly([(cx - s * 0.45, cy + s * 0.02), (cx - s * 0.12, cy + s * 0.34), (cx + s * 0.48, cy - s * 0.32)]),
                  stroke(color, w)], "Check")


def icon_plus(cx, cy, s, color, w=1.6):
    return group([poly([(cx - s / 2, cy), (cx + s / 2, cy)]), poly([(cx, cy - s / 2), (cx, cy + s / 2)]),
                  stroke(color, w)], "Más")


def icon_bolt(cx, cy, s, color):
    pts = [(0.1, -0.5), (-0.32, 0.08), (-0.02, 0.08), (-0.1, 0.5), (0.32, -0.08), (0.02, -0.08)]
    return group([poly([(cx + x * s, cy + y * s) for x, y in pts], True), fill(color)], "Rayo")


def icon_search(cx, cy, s, color, w=1.5):
    return group([ellipse(cx - s * 0.08, cy - s * 0.08, s * 0.62), poly([(cx + s * 0.18, cy + s * 0.18), (cx + s * 0.45, cy + s * 0.45)]),
                  stroke(color, w)], "Lupa")


def icon_phone(cx, cy, s, color, w=1.4):
    return group([rect(cx - s * 0.3, cy - s * 0.5, s * 0.6, s, s * 0.14), stroke(color, w),
                  ], "Móvil")


def icon_lock(cx, cy, s, color, w=1.2):
    return group([
        group([rect(cx - s * 0.38, cy - s * 0.05, s * 0.76, s * 0.55, s * 0.12), fill(color)]),
        group([sh([(cx - s * 0.22, cy - s * 0.05), (cx - s * 0.22, cy - s * 0.22), (cx + s * 0.22, cy - s * 0.22), (cx + s * 0.22, cy - s * 0.05)],
                  [(0, 0), (0, s * 0.12), (-s * 0.12, 0), (0, 0)], [(0, 0), (0, -s * 0.24), (0, s * 0.24), (0, 0)], False),
               stroke(color, w)]),
    ], "Candado")


def icon_cart(cx, cy, s, color, w=1.4):
    return group([
        group([poly([(cx - s * 0.5, cy - s * 0.42), (cx - s * 0.32, cy - s * 0.42), (cx - s * 0.18, cy + s * 0.2), (cx + s * 0.38, cy + s * 0.2),
                     (cx + s * 0.5, cy - s * 0.22), (cx - s * 0.26, cy - s * 0.22)]), stroke(color, w)]),
        group([ellipse(cx - s * 0.12, cy + s * 0.44, s * 0.16), ellipse(cx + s * 0.32, cy + s * 0.44, s * 0.16), fill(color)]),
    ], "Carrito")


def icon_chat(cx, cy, s, color):
    return group([
        group([rect(cx - s * 0.5, cy - s * 0.4, s, s * 0.7, s * 0.22), fill(color)]),
        group([poly([(cx - s * 0.28, cy + s * 0.2), (cx - s * 0.36, cy + s * 0.5), (cx - s * 0.02, cy + s * 0.26)], True), fill(color)]),
    ], "Chat")


def icon_heart(cx, cy, s, color):
    v = [(cx, cy + s * 0.42), (cx - s * 0.5, cy - s * 0.08), (cx, cy - s * 0.3), (cx + s * 0.5, cy - s * 0.08)]
    i = [(s * 0.2, s * 0.0), (-s * 0.0, s * 0.22), (-s * 0.12, -s * 0.24), (s * 0.0, -s * 0.3)]
    o = [(-s * 0.2, s * 0.0), (s * 0.0, -s * 0.3), (s * 0.12, -s * 0.24), (s * 0.0, s * 0.22)]
    # corazón con dos lóbulos
    v = [(cx, cy + s * 0.45), (cx - s * 0.5, cy - s * 0.05), (cx - s * 0.25, cy - s * 0.42), (cx, cy - s * 0.22),
         (cx + s * 0.25, cy - s * 0.42), (cx + s * 0.5, cy - s * 0.05)]
    i = [(s * 0.25, -s * 0.2), (s * 0.0, s * 0.2), (-s * 0.16, s * 0.0), (-s * 0.06, -s * 0.14), (-s * 0.12, s * 0.0), (s * 0.0, -s * 0.2)]
    o = [(-s * 0.25, -s * 0.2), (s * 0.0, -s * 0.2), (s * 0.12, s * 0.0), (s * 0.06, -s * 0.14), (s * 0.16, s * 0.0), (s * 0.0, s * 0.2)]
    return group([sh(v, i, o), fill(color)], "Corazón")


def icon_cursor(x, y, s, color, outline="#ffffff"):
    pts = [(0, 0), (0, 1.0), (0.27, 0.76), (0.46, 1.16), (0.62, 1.08), (0.43, 0.69), (0.78, 0.66)]
    p = [(x + a * s, y + b * s) for a, b in pts]
    return group([poly(p, True), fill(color), stroke(outline, 1.2)], "Cursor")


def leaf(cx, cy, w, h, rot, color, op=1):
    return group([ellipse(0, 0, w, h), fill(color, op)], "Hoja", p=(cx, cy), r=rot)


# ---------------------------------------------------------------- animación
EASE_OUT = (0.22, 1, 0.36, 1)
EASE_IO = (0.6, 0, 0.3, 1)


def kf(points, dim):
    out = []
    for n, pt in enumerate(points):
        t, val = pt[0], pt[1]
        ease = pt[2] if len(pt) > 2 else EASE_OUT
        k = {"t": t, "s": val if isinstance(val, list) else [val]}
        if n < len(points) - 1:
            k["o"] = {"x": [ease[0]] * dim, "y": [ease[1]] * dim}
            k["i"] = {"x": [ease[2]] * dim, "y": [ease[3]] * dim}
        out.append(k)
    return {"a": 1, "k": out}


def anim1(points):
    return kf(points, 1)


class Scene:
    def __init__(self, name, dark):
        self.name, self.dark = name, dark
        self.layers = []
        self.ind = 1

    def add(self, items, anchor=(0, 0), anim=None, nm="Capa", masks=None, effects=None, parent=1):
        self.ind += 1
        ax, ay = anchor
        ks = {"o": S(100), "r": S(0), "p": S([R(ax), R(ay)]), "a": S([R(ax), R(ay)]), "s": S([100, 100])}
        if anim:
            ks.update(make_anim(anim, ax, ay))
        layer = {"ddd": 0, "ind": self.ind, "ty": 4, "nm": nm, "sr": 1, "ks": ks, "ao": 0,
                 "shapes": paint_order(items if isinstance(items, list) else [items]), "ip": 0, "op": OP, "st": 0, "bm": 0}
        if parent:
            layer["parent"] = parent
        if masks:
            layer["hasMask"] = True
            layer["masksProperties"] = [{"inv": False, "mode": "a", "pt": S(m), "o": S(100), "x": S(0), "nm": "Máscara"}
                                        for m in masks]
        if effects:
            layer["ef"] = effects
        self.layers.append(layer)
        return layer

    def build(self, window_anim, w=W, h=H, op=OP):
        null = {"ddd": 0, "ind": 1, "ty": 3, "nm": "Ventana", "sr": 1, "ao": 0, "ip": 0, "op": op, "st": 0, "bm": 0,
                "ks": window_anim}
        for layer in self.layers:
            layer["op"] = op
        return {"v": "5.7.4", "fr": FR, "ip": 0, "op": op, "w": w, "h": h, "nm": self.name, "ddd": 0, "assets": [],
                "layers": list(reversed(self.layers)) + [null]}


def make_anim(a, ax, ay):
    kind, t0 = a["k"], a["t"]
    d = a.get("d", 26)
    ks = {}
    if kind == "up":
        dy = a.get("dy", 10)
        sc = a.get("s", 94)
        ks["o"] = anim1([(t0, 0), (t0 + d * 0.6, 100)])
        ks["p"] = kf([(t0, [ax, ay + dy]), (t0 + d, [ax, ay])], 2)
        ks["s"] = kf([(t0, [sc, sc]), (t0 + d, [100, 100])], 2)
    elif kind == "left":
        dx = a.get("dx", -12)
        ks["o"] = anim1([(t0, 0), (t0 + d * 0.6, 100)])
        ks["p"] = kf([(t0, [ax + dx, ay]), (t0 + d, [ax, ay])], 2)
    elif kind == "pop":
        over = a.get("over", 112)
        ks["o"] = anim1([(t0, 0), (t0 + 6, 100)])
        ks["s"] = kf([(t0, [0, 0]), (t0 + d * 0.6, [over, over], EASE_IO), (t0 + d, [100, 100])], 2)
    elif kind == "wipe":
        ks["o"] = anim1([(t0, 0), (t0 + 4, 100)])
        ks["s"] = kf([(t0, [0, 100]), (t0 + d, [100, 100])], 2)
    elif kind == "grow":
        ks["o"] = anim1([(t0, 0), (t0 + 4, 100)])
        ks["s"] = kf([(t0, [100, 0]), (t0 + d, [100, 100])], 2)
    elif kind == "fade":
        ks["o"] = anim1([(t0, 0), (t0 + d, 100)])
    elif kind == "raw":
        ks.update(a["ks"])
    return ks


def window_anim(cx=W / 2, cy=H / 2):
    return {"o": S(100), "r": S(0), "a": S([cx, cy]),
            "p": kf([(0, [cx, cy + 18]), (34, [cx, cy])], 2),
            "s": kf([(0, [90, 90]), (34, [100, 100])], 2)}


def drop_shadow(color="#1a4fe0", opacity=0.14, distance=10, softness=40):
    return [{"ty": 25, "nm": "Sombra", "np": 8, "mn": "ADBE Drop Shadow", "ix": 1, "en": 1, "ef": [
        {"ty": 2, "nm": "Shadow Color", "mn": "ADBE Drop Shadow-0001", "ix": 1, "v": S(rgb(color))},
        {"ty": 0, "nm": "Opacity", "mn": "ADBE Drop Shadow-0002", "ix": 2, "v": S(round(255 * opacity))},
        {"ty": 0, "nm": "Direction", "mn": "ADBE Drop Shadow-0003", "ix": 3, "v": S(180)},
        {"ty": 0, "nm": "Distance", "mn": "ADBE Drop Shadow-0004", "ix": 4, "v": S(distance)},
        {"ty": 0, "nm": "Softness", "mn": "ADBE Drop Shadow-0005", "ix": 5, "v": S(softness)},
        {"ty": 7, "nm": "Shadow Only", "mn": "ADBE Drop Shadow-0006", "ix": 6, "v": S(0)}]}]
