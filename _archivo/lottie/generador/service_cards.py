"""Escenas de las tarjetas de servicios de la portada (assets/lottie/card-*.json).

Uso, desde esta carpeta:  python service_cards.py
"""
import json
import os
from lot import *

CW, CH, COP = 300, 170, 150


def bar(th, x, y, w, h=5):
    return group([rect(x, y, w, h, h / 2), fill(*th["bar"])], "Barra")


def static_null():
    return {"o": S(100), "r": S(0), "a": S([0, 0]), "p": S([0, 0]), "s": S([100, 100])}


def chip(x, y, w, label, icon=None, color="primary", text_color="navy", dark=False):
    h = 18
    tx_off = 19 if icon else 8
    # Ancho según el texto, con el mismo margen a la derecha que a la izquierda.
    auto = tx_off + text_width(label, INTER, 600, 6.8) + 8
    if w is None or w < auto:
        if w is not None and x > 150:   # chips de la derecha: se mantiene el borde derecho
            x -= auto - w
        w = auto
    items = soft_shadow(x, y, w, h, 9, "deep", 0.9) + [group([rect(x, y, w, h, 9), fill("white")])]
    tx = x + tx_off
    if icon:
        items += [group([ellipse(x + 10, y + 9, 12), fill(color, 0.16)]), icon(x + 10, y + 9, color)]
    items.append(t_inter(label, 6.8, tx, y + 11.6, text_color, 600))
    return items


def mini_browser(x, y, w, h, url, dark=False):
    items = []
    if not dark:
        items += soft_shadow(x, y, w, h, 10, "deep", 1.1)
        items.append(group([rect(x, y, w, h, 10), fill("white"), stroke("navy", 0.8, 0.06)]))
        dot, pill, txt = ("line", 1), ("bg", 1), "steel"
    else:
        items.append(group([rect(x, y, w, h, 10), lgrad((0, y), (0, y + h), [(0, "white", 0.09), (1, "white", 0.03)]),
                            stroke("white", 0.8, 0.14)]))
        dot, pill, txt = ("white", 0.18), ("white", 0.06), "steel"
    for k in range(3):
        items.append(group([ellipse(x + 10 + k * 7, y + 9, 4.4), fill(*dot)]))
    items.append(group([rect(x + 34, y + 4, w - 68, 10, 5), fill(*pill)]))
    items.append(icon_lock(x + 41, y + 9.4, 4, "mint"))
    items.append(t_inter(url, 5.6, x + 46, y + 11.1, txt))
    items.append(group([poly([(x, y + 18), (x + w, y + 18)]), stroke("white" if dark else "navy", 0.8, 0.08 if dark else 0.06)]))
    return items


# ------------------------------------------------------------------ web y tiendas
def card_web():
    sc = Scene("Bstudio - Tarjeta web", False)
    bx, by, bw, bh = 46, 20, 208, 132
    sc.add(mini_browser(bx, by, bw, bh, "tunegocio.com"), anchor=(150, 86), anim={"k": "up", "t": 0, "s": 94}, nm="Navegador")
    hx, hy, hw, hh = bx + 8, by + 25, bw - 16, 40
    sc.add([group([rect(hx, hy, hw, hh, 7), lgrad((hx, hy), (hx + hw, hy + hh), [(0, "deep", 1), (0.6, "primary", 1), (1, "mint", 1)])]),
            group([ellipse(hx + hw - 26, hy + 14, 12), fill("white", 0.9)])],
           anchor=(hx, hy + hh / 2), anim={"k": "wipe", "t": 12, "d": 24}, nm="Hero")
    sc.add([t_sora("Abierto 24/7", 9.5, hx + 9, hy + 18, "white"), t_inter("Compra cuando quieras", 5.8, hx + 9, hy + 28, "white", 500, op=0.85)],
           anchor=(hx + 9, hy + 20), anim={"k": "up", "t": 26, "dy": 5}, nm="Hero texto")
    sc.add([group([rect(hx + hw - 44, hy + 25, 36, 10, 5), fill("white")]),
            t_inter("Comprar", 5.6, hx + hw - 26, hy + 31.9, "deep", 700, align="center")],
           anchor=(hx + hw - 26, hy + 30), anim={"k": "pop", "t": 34, "d": 18}, nm="Hero botón")
    prods = [("Monstera", "$24", "mintsoft"), ("Taza", "$12", "ambersoft"), ("Cactus", "$9", "coralsoft")]
    for k, (nm_, pr, bg) in enumerate(prods):
        x = hx + k * 66
        y = hy + hh + 7
        it = [group([rect(x, y, 60, 52, 7), fill("white"), stroke("navy", 0.8, 0.07)]), group([rect(x + 4, y + 4, 52, 24, 5), fill(bg)])]
        if k == 0:
            it += [leaf(x + 26, y + 15, 6, 13, -30, "#12b886"), leaf(x + 34, y + 15, 6, 13, 30, "mint"),
                   group([poly([(x + 24, y + 20), (x + 36, y + 20), (x + 34.5, y + 27), (x + 25.5, y + 27)], True), fill("primary")])]
        elif k == 1:
            it += [group([ellipse(x + 36, y + 17, 6), stroke("amberdeep", 1.6)]), group([rect(x + 24, y + 11, 12, 14, 2.5), fill("amber")])]
        else:
            it += [group([rect(x + 27, y + 9, 6, 14, 3), fill("#20c997")]), group([rect(x + 22, y + 13, 4, 7, 2), fill("#12b886")]),
                   group([poly([(x + 24, y + 21), (x + 36, y + 21), (x + 34.5, y + 27), (x + 25.5, y + 27)], True), fill("coral")])]
        it += [t_inter(nm_, 5.8, x + 5, y + 36, "navy", 600), t_sora(pr, 7.2, x + 5, y + 46, "navy"),
               group([ellipse(x + 50, y + 43, 10), fill("primary")]), icon_plus(x + 50, y + 43, 3.6, "white", 1.1)]
        sc.add(it, anchor=(x + 30, y + 26), anim={"k": "up", "t": 34 + k * 8, "dy": 8}, nm=f"Producto {k}")
    sc.add(chip(10, 146, None, "Top 1 en búsquedas", lambda cx, cy, c: icon_search(cx, cy, 6.5, c, 1.1), "primary"),
           anchor=(56, 155), anim={"k": "pop", "t": 70, "d": 22, "over": 108}, nm="Chip búsquedas")
    sc.add(chip(214, 10, 78, "+38% clientes", lambda cx, cy, c: group([poly([(cx, cy + 3), (cx, cy - 3)]), poly([(cx - 2.6, cy - 0.6), (cx, cy - 3.2), (cx + 2.6, cy - 0.6)]),
                                                                       stroke(c, 1.2)]), "mintdeep"),
           anchor=(253, 19), anim={"k": "pop", "t": 82, "d": 22, "over": 108}, nm="Chip clientes")
    return sc


# ------------------------------------------------------------------ software
def card_software():
    sc = Scene("Bstudio - Tarjeta software", True)
    bx, by, bw, bh = 30, 16, 240, 138
    sc.add(mini_browser(bx, by, bw, bh, "app.tuempresa.com", dark=True), anchor=(150, 85), anim={"k": "up", "t": 0, "s": 94}, nm="App")
    for k in range(4):
        y = by + 26 + k * 15
        it = []
        if k == 0:
            it.append(group([rect(bx + 6, y - 1, 38, 12, 4), lgrad((bx + 6, 0), (bx + 44, 0), [(0, "primary", 1), (1, "deep", 1)])]))
        it += [group([rect(bx + 10, y + 2.5, 5, 5, 1.5), stroke("white" if k == 0 else "steel", 0.9)]),
               bar({"bar": ("white", 0.5 if k == 0 else 0.16)}, bx + 19, y + 3.5, [20, 16, 18, 14][k], 3)]
        sc.add(it, anchor=(bx + 6, y + 5), anim={"k": "left", "t": 10 + k * 5, "dx": -6}, nm=f"Menú {k}")
    kp = [("Horas ahorradas", "128 h", "+40%"), ("Pedidos hoy", "384", "+12%")]
    for k, (lb, val, dl) in enumerate(kp):
        x, y, w, h = bx + 52 + k * 92, by + 25, 84, 38
        sc.add([group([rect(x, y, w, h, 7), fill("white", 0.06), stroke("white", 0.7, 0.09)]), t_inter(lb, 5.6, x + 7, y + 11, "steel"),
                t_sora(val, 12, x + 7, y + 28, "white"), group([rect(x + w - 27, y + 19, 21, 10, 5), fill("mint", 0.17)]),
                t_inter(dl, 5.4, x + w - 16.5, y + 25.9, "mint", 700, align="center")],
               anchor=(x + w / 2, y + h / 2), anim={"k": "up", "t": 20 + k * 8, "dy": 6}, nm=f"KPI {k}")
    cx, cy, cw, ch = bx + 52, by + 70, 176, 60
    sc.add(group([rect(cx, cy, cw, ch, 7), fill("white", 0.06), stroke("white", 0.7, 0.09)]), anchor=(cx + cw / 2, cy + ch / 2),
           anim={"k": "up", "t": 34, "dy": 6}, nm="Gráfico")
    vals = [0.35, 0.55, 0.45, 0.7, 0.6, 0.85, 1.0]
    for k, v in enumerate(vals):
        x = cx + 10 + k * 23.5
        hgt = 40 * v
        col = [lgrad((0, cy + 52 - hgt), (0, cy + 52), [(0, "mint" if k == 6 else "light", 1), (1, "mint" if k == 6 else "primary", 1)])]
        sc.add(group([rect(x, cy + 52 - hgt, 13, hgt, 3)] + col), anchor=(x + 6.5, cy + 52), anim={"k": "grow", "t": 44 + k * 5, "d": 22},
               nm=f"Barra {k}")
    tx, ty = 168, 142
    sc.add(soft_shadow(tx, ty, 120, 22, 11, "ink", 1.6) + [group([rect(tx, ty, 120, 22, 11), fill("white")]),
                                                         icon_bolt(tx + 12, ty + 11, 9, "amber"),
                                                         t_inter("Facturas automáticas", 6.6, tx + 21, ty + 13.4, "navy", 600)],
           anchor=(tx + 60, ty + 11), anim={"k": "up", "t": 86, "dy": 8}, nm="Automatización")
    sc.add(group([rect(tx + 96, ty + 6, 18, 10, 5), fill("line")]), anim={"k": "fade", "t": 86, "d": 8}, nm="Interruptor")
    sc.add(group([rect(tx + 96, ty + 6, 18, 10, 5), fill("mint")]), anim={"k": "fade", "t": 108, "d": 10}, nm="Interruptor activo")
    sc.add(group([ellipse(0, 0, 7), fill("white")]), nm="Interruptor bola", anim={"k": "raw", "t": 0, "ks": {
        "o": anim1([(86, 0), (94, 100)]), "p": kf([(100, [tx + 101, ty + 11]), (116, [tx + 109, ty + 11], EASE_IO)], 2)}})
    return sc


# ------------------------------------------------------------------ diseño
def card_design():
    sc = Scene("Bstudio - Tarjeta diseño", False)
    fx, fy, fw, fh = 112, 10, 78, 152
    sc.add(soft_shadow(fx, fy, fw, fh, 12, "deep", 1.2) + [group([rect(fx, fy, fw, fh, 12), fill("white"), stroke("navy", 0.8, 0.08)])],
           anchor=(fx + fw / 2, fy + fh / 2), anim={"k": "up", "t": 0, "s": 92}, nm="Móvil")
    ix, iw = fx + 6, fw - 12
    sc.add([group([ellipse(ix + 4, fy + 11, 6), lgrad((ix + 1, fy + 8), (ix + 7, fy + 14), [(0, "mint", 1), (1, "primary", 1)])]),
            group([poly([(ix + iw - 8, fy + 9), (ix + iw - 1, fy + 9)]), poly([(ix + iw - 8, fy + 12.5), (ix + iw - 1, fy + 12.5)]), stroke("navy", 1)])],
           anim={"k": "fade", "t": 10, "d": 10}, nm="Cabecera")
    hy = fy + 20
    sc.add([group([rect(ix, hy, iw, 38, 7), lgrad((ix, hy), (ix + iw, hy + 38), [(0, "primary", 1), (1, "mint", 1)])]),
            group([ellipse(ix + 14, hy + 12, 9), fill("white", 0.9)])], anchor=(ix + iw / 2, hy + 19),
           anim={"k": "up", "t": 14, "s": 90}, masks=[mask_rrect(ix, hy, iw, 38, 7)], nm="Imagen")
    sc.add(t_sora("Tu pedido", 8, ix + 1, hy + 52, "navy"), anchor=(ix, hy + 50), anim={"k": "up", "t": 22, "dy": 5}, nm="Título")
    sc.add(bar({"bar": ("line", 1)}, ix + 1, hy + 57, 50, 3), anchor=(ix, hy + 58), anim={"k": "wipe", "t": 26}, nm="Texto")
    for k, (lb, col) in enumerate([("Talla M", "primary"), ("Envío 24 h", "mint")]):
        y = hy + 65 + k * 17
        sc.add([group([rect(ix, y, iw, 13, 4), fill("bg")]), group([ellipse(ix + 6, y + 6.5, 4.5), fill(col)]),
                t_inter(lb, 5.6, ix + 12, y + 8.6, "navy", 600)], anchor=(ix + iw / 2, y + 6.5), anim={"k": "up", "t": 30 + k * 6, "dy": 5},
               nm=f"Opción {k}")
    by_ = fy + fh - 22
    sc.add([group([rect(ix, by_, iw, 15, 6), lgrad((ix, 0), (ix + iw, 0), [(0, "primary", 1), (1, "deep", 1)])]),
            t_inter("Comprar", 6.2, ix + iw / 2, by_ + 10, "white", 700, align="center")], anchor=(ix + iw / 2, by_ + 7.5),
           nm="Botón", anim={"k": "raw", "t": 0, "ks": {"o": anim1([(42, 0), (48, 100)]),
                                                         "s": kf([(42, [0, 0]), (54, [110, 110], EASE_IO), (62, [100, 100]), (118, [100, 100]),
                                                                  (123, [90, 90], EASE_IO), (132, [100, 100])], 2)}})
    # Estilos a la izquierda
    sx, sy = 18, 34
    sc.add(soft_shadow(sx, sy, 78, 50, 9, "deep", 1) + [group([rect(sx, sy, 78, 50, 9), fill("white")]),
                                                      t_inter("Colores", 5.8, sx + 8, sy + 12, "muted", 600)],
           anchor=(sx + 39, sy + 25), anim={"k": "left", "t": 20}, nm="Colores")
    for k, col in enumerate(["primary", "mint", "navy", "amber"]):
        cx = sx + 15 + k * 16
        sc.add(group([ellipse(cx, sy + 30, 11), fill(col)]), anchor=(cx, sy + 30), anim={"k": "pop", "t": 30 + k * 4, "d": 16}, nm=f"Color {k}")
    sc.add(soft_shadow(sx, sy + 58, 78, 44, 9, "deep", 1) + [group([rect(sx, sy + 58, 78, 44, 9), fill("white")]),
                                                           t_sora("Aa", 17, sx + 8, sy + 89, "navy"),
                                                           t_inter("Sora", 6.2, sx + 38, sy + 80, "navy", 600),
                                                           t_inter("Legible", 5.6, sx + 38, sy + 89, "steel")],
           anchor=(sx + 39, sy + 80), anim={"k": "left", "t": 30}, nm="Tipografía")
    # Recorrido del cliente a la derecha
    rx = 214
    steps = ["Entra", "Elige", "Compra"]
    sc.add(group([poly([(rx + 7, 44), (rx + 7, 112)]), stroke("primary", 1.4, 0.35, dash=(2.5, 2.5))]),
           anim={"k": "fade", "t": 40, "d": 14}, nm="Recorrido línea")
    for k, st in enumerate(steps):
        y = 44 + k * 34
        last = k == 2
        it = soft_shadow(rx + 14, y - 9, 62, 18, 9, "deep", 0.8) + [
            group([rect(rx + 14, y - 9, 62, 18, 9), fill("white")]),
            t_inter(st, 6.8, rx + 22, y + 2.4, "deep" if last else "navy", 700 if last else 600)]
        sc.add(it, anchor=(rx + 14, y), anim={"k": "left", "t": 56 + k * 14, "dx": -8}, nm=f"Paso {st}")
        sc.add([group([ellipse(rx + 7, y, 13), fill("mint" if not last else "primary")]), icon_check(rx + 7, y, 6, "white", 1.3)],
               anchor=(rx + 7, y), anim={"k": "pop", "t": 62 + k * 14, "d": 18}, nm=f"Paso check {k}")
    sc.add([icon_cursor(0, 0, 11, "coral")], nm="Cursor", anim={"k": "raw", "t": 0, "ks": {
        "o": anim1([(96, 0), (102, 100)]), "p": kf([(96, [205, 168]), (118, [ix + iw - 9, by_ + 7], EASE_IO)], 2),
        "s": kf([(118, [100, 100]), (123, [86, 86], EASE_IO), (132, [100, 100])], 2)}})
    return sc


if __name__ == "__main__":
    for name, fn in [("web", card_web), ("software", card_software), ("design", card_design)]:
        data = fn().build(static_null(), CW, CH, COP)
        path = f"{ROOT}/assets/lottie/card-{name}.json"
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            json.dump(data, f, ensure_ascii=False, separators=(",", ":"))
        print(name, os.path.getsize(path) // 1024, "KB")
