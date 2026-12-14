"""Las 5 animaciones de servicios (assets/lottie/feature-*.json).

Uso, desde esta carpeta:  python scenes.py            -> regenera las 5
                          python scenes.py web software -> solo esas
Necesita: pip install fonttools brotli
"""
import json
import sys
from lot import *

X0, Y0, WW, WH, WR = 25, 22, 441, 381, 16
L, RT, T, B = 41, 450, 88, 387


def theme(dark):
    if dark:
        return dict(dark=True, text="white", sub="steel", card=("white", 0.055), cardst=("white", 0.08),
                    bar=("white", 0.16), line=("white", 0.08))
    return dict(dark=False, text="navy", sub="muted", card=("white", 1), cardst=("navy", 0.08),
                bar=("line", 1), line=("navy", 0.07))


def card(th, x, y, w, h, r=10, fillc=None, op=None):
    f = fill(*(fillc if fillc else th["card"])) if not op else fill(fillc[0], op)
    return group([rect(x, y, w, h, r), f, stroke(th["cardst"][0], 1, th["cardst"][1])], "Tarjeta")


def bar(th, x, y, w, h=5, color=None, op=None):
    c = (color, op if op is not None else 1) if color else th["bar"]
    return group([rect(x, y, w, h, h / 2), fill(*c)], "Barra")


def logo(x, cy, th, size=13):
    k = size / 40
    mx, my = x, cy - size / 2
    P = lambda a, b: (mx + a * k, my + b * k)
    return group([
        group([rect(mx, my, size, size, size * 0.28),
               lgrad((mx, my), (mx + size, my + size), [(0, "#4a80ff", 1), (0.7, "deep", 1), (1, "deep", 1)])]),
        group([rect(*P(10, 8), 5.5 * k, 25 * k, 2.75 * k), fill("white")]),
        group([ellipse(*P(22.5, 24.25), 12 * k), stroke("white", 5.5 * k)]),
        group([rect(*P(26.5, 7.5), 6 * k, 6 * k, 1.6 * k), fill("mint")]),
        t_sora("Bstudio", 10.5, x + size + 5, cy + 3.8, th["text"]),
    ], "Logo")


def frame(sc, th, avatar_extra=None, url="tunegocio.com"):
    dark = th["dark"]
    win = rrect_path(X0, Y0, WW, WH, WR)
    if dark:
        bg = [rect(X0, Y0, WW, WH, WR), lgrad((0, Y0), (0, Y0 + WH), [(0, "white", 0.085), (1, "white", 0.02)]),
              stroke("white", 1, 0.14)]
        eff = None
    else:
        bg = [rect(X0, Y0, WW, WH, WR), lgrad((0, Y0), (0, Y0 + WH), [(0, "white", 0.92), (1, "white", 0.72)]),
              stroke("navy", 1, 0.08)]
        eff = None
    shadow = [] if dark else soft_shadow(X0, Y0, WW, WH, WR, "deep", 1.3)
    sc.add(shadow + [group(bg, "Fondo")], anim={"k": "raw", "t": 0, "ks": {"o": anim1([(0, 0), (20, 100)])}}, nm="Ventana fondo",
           effects=eff)
    # Manchas de luz
    if dark:
        blobs = [group([ellipse(392, 92, 230), rgrad((392, 92), (507, 92), [(0, "primary", 0.42), (1, "primary", 0)])]),
                 group([ellipse(104, 330, 210), rgrad((104, 330), (209, 330), [(0, "#0f9fb0", 0.5), (1, "#0f9fb0", 0)])])]
    else:
        blobs = [group([ellipse(400, 110, 260), rgrad((400, 110), (530, 110), [(0, "mint", 0.16), (1, "mint", 0)])]),
                 group([ellipse(90, 300, 240), rgrad((90, 300), (210, 300), [(0, "primary", 0.13), (1, "primary", 0)])])]
    sc.add(blobs, nm="Luces", masks=[{"v": [[R(a), R(b)] for a, b in win[0]], "i": [[R(a), R(b)] for a, b in win[1]],
                                      "o": [[R(a), R(b)] for a, b in win[2]], "c": True}],
           anim={"k": "fade", "t": 6, "d": 40})
    # Cabecera
    hy = Y0 + 25
    sc.add(group([poly([(X0, Y0 + 50), (X0 + WW, Y0 + 50)]), stroke(*th["line"][:1], 1, th["line"][1])], "Línea"),
           anim={"k": "fade", "t": 10, "d": 20}, nm="Separador")
    sc.add(logo(X0 + 18, hy, th), anchor=(X0 + 18, hy), anim={"k": "up", "t": 14, "dy": 6}, nm="Logo")
    px, pw = X0 + 112, 214
    sc.add(group([rect(px, hy - 11, pw, 22, 11), fill("white" if dark else "navy", 0.05 if dark else 0.035),
                  stroke("white" if dark else "navy", 1, 0.14 if dark else 0.1)], "Barra URL"),
           anchor=(px, hy), anim={"k": "wipe", "t": 18, "d": 26}, nm="Barra URL")
    sc.add([icon_lock(px + 13, hy + 0.5, 7, "mint"), t_inter(url, 8, px + 22, hy + 2.9, th["sub"])],
           anim={"k": "fade", "t": 34, "d": 14}, nm="URL")
    ax = X0 + WW - 30
    av = [group([ellipse(ax, hy, 22), lgrad((ax - 11, hy - 11), (ax + 11, hy + 11), [(0, "#4a80ff", 1), (1, "deep", 1)])])]
    if avatar_extra:
        av += avatar_extra(ax, hy)
    sc.add(av, anchor=(ax, hy), anim={"k": "pop", "t": 26}, nm="Avatar")
    return ax, hy


# ===================================================================== WEB
def scene_web(dark=True):
    th = theme(dark)
    FG, LT = ("white", "lt") if dark else ("navy", "muted")
    sc = Scene("Bstudio - Páginas web", dark)
    frame(sc, th, url="cafearoma.com")
    hx, hy, hw, hh = L, T, 246, 150
    hero = rrect_path(hx, hy, hw, hh, 12)
    hmask = {"v": [[R(a), R(b)] for a, b in hero[0]], "i": [[R(a), R(b)] for a, b in hero[1]],
             "o": [[R(a), R(b)] for a, b in hero[2]], "c": True}
    sc.add(group([rect(hx, hy, hw, hh, 12), lgrad((hx, hy), (hx + hw, hy + hh),
                                                  [(0, "deep", 1), (0.55, "primary", 1), (1, "mint", 1)])]),
           anchor=(hx + hw / 2, hy + hh / 2), anim={"k": "up", "t": 44, "s": 92}, nm="Hero")
    sc.add([group([ellipse(236, 122, 64), rgrad((236, 122), (268, 122), [(0, "white", 0.45), (1, "white", 0)])]),
            group([ellipse(236, 122, 30), fill("white", 0.95)])], anchor=(236, 122), anim={"k": "pop", "t": 58},
           nm="Sol")
    back = sh([(hx, 200), (hx + 90, 168), (hx + hw, 190), (hx + hw, hy + hh), (hx, hy + hh)],
              [(0, 0), (-40, 0), (-50, -6), (0, 0), (0, 0)], [(30, -12), (50, 0), (0, 0), (0, 0), (0, 0)])
    sc.add(group([back, fill("navy", 0.32)]), anchor=(hx + hw / 2, hy + hh), anim={"k": "up", "t": 62, "dy": 16, "s": 100},
           masks=[hmask], nm="Colina fondo")
    front = sh([(hx, 214), (hx + 150, 196), (hx + hw, 220), (hx + hw, hy + hh), (hx, hy + hh)],
               [(0, 0), (-60, 0), (-40, -10), (0, 0), (0, 0)], [(50, -16), (40, 0), (0, 0), (0, 0), (0, 0)])
    sc.add(group([front, fill("navy", 0.55)]), anchor=(hx + hw / 2, hy + hh), anim={"k": "up", "t": 68, "dy": 16, "s": 100},
           masks=[hmask], nm="Colina")
    sc.add([group([rect(hx + 12, hy + 12, 66, 16, 8), fill("white", 0.2)]), group([ellipse(hx + 22, hy + 20, 5), fill("mint")]),
            t_inter("Abierto hoy", 7.5, hx + 29, hy + 22.7, "white", 600)], anchor=(hx + 12, hy + 20),
           anim={"k": "left", "t": 74}, nm="Etiqueta")
    sc.add(t_sora("Café Aroma", 19, hx + 14, hy + 124, "white"), anchor=(hx + 14, hy + 124), anim={"k": "up", "t": 78},
           nm="Título hero")
    sc.add(t_inter("Tostado artesanal desde 1998", 8, hx + 14, hy + 138, "white", 500, op=0.85),
           anchor=(hx + 14, hy + 138), anim={"k": "up", "t": 84}, nm="Subtítulo hero")

    cx = 299
    sc.add(t_sora("Reserva tu mesa", 12.5, cx, 104, FG, 600), anchor=(cx, 104), anim={"k": "up", "t": 70}, nm="Título")
    for k in range(5):
        sc.add(group([star(cx + 5 + k * 11, 118, 4.8), fill("amber")]), anchor=(cx + 5 + k * 11, 118),
               anim={"k": "pop", "t": 84 + k * 4, "d": 18}, nm=f"Estrella {k}")
    sc.add([t_inter("4,9", 9, cx + 58, 121.3, FG, 700), t_inter("(320 reseñas)", 8, cx + 74, 121.3, "steel")],
           anim={"k": "fade", "t": 104, "d": 16}, nm="Valoración")
    for k, w in enumerate([151, 128, 140]):
        sc.add(bar(th, cx, 134 + k * 10, w), anchor=(cx, 136), anim={"k": "wipe", "t": 94 + k * 6}, nm=f"Texto {k}")
    sc.add([group([rect(cx, 170, 112, 26, 9), lgrad((cx, 170), (cx + 112, 196), [(0, "primary", 1), (1, "deep", 1)])]),
            t_inter("Reservar ahora", 9, cx + 56, 186.2, "white", 600, align="center")],
           anchor=(cx + 56, 183), anim={"k": "pop", "t": 114, "over": 106}, nm="Botón")
    for k, (lbl, col) in enumerate([("Terraza", "mint"), ("Para llevar", "light")]):
        x = cx + k * 70
        w = 62 if k == 0 else 76
        sc.add([card(th, x, 208, w, 22, 11), group([ellipse(x + 11, 219, 5), fill(col)]),
                t_inter(lbl, 7.5, x + 19, 221.7, LT, 600)], anchor=(x, 219), anim={"k": "left", "t": 122 + k * 6},
               nm=f"Chip {lbl}")

    feats = [("Carga en 1 s", "Rápida en el móvil", "mint", icon_bolt),
             ("Top en Google", "SEO desde el inicio", "light", icon_search),
             ("100 % adaptable", "Móvil, tablet y PC", "amber", icon_phone)]
    for k, (t1, t2, col, ic) in enumerate(feats):
        x, y = L + k * 140, 250
        icon = ic(x + 21, y + 26, 11, col) if ic is icon_bolt else ic(x + 21, y + 26, 11, col, 1.4)
        sc.add([card(th, x, y, 129, 52, 12), group([ellipse(x + 21, y + 26, 26), fill(col, 0.16)]), icon,
                t_inter(t1, 8.5, x + 40, y + 23.5, FG, 600), t_inter(t2, 7.2, x + 40, y + 35, "steel")],
               anchor=(x + 64, y + 26), anim={"k": "up", "t": 128 + k * 8}, nm=f"Ventaja {k}")

    # Visitas
    vx, vy, vw, vh = L, 314, 196, 73
    sc.add([card(th, vx, vy, vw, vh, 12), t_inter("Visitas esta semana", 7.5, vx + 12, vy + 18, "steel"),
            t_sora("1.240", 17, vx + 12, vy + 42, FG),
            group([rect(vx + 12, vy + 50, 34, 13, 6.5), fill("mint", 0.18)]),
            t_inter("+38%", 7, vx + 29, vy + 59.2, "mint", 700, align="center")],
           anchor=(vx + vw / 2, vy + vh / 2), anim={"k": "up", "t": 150}, nm="Visitas")
    pts = [(vx + 92, vy + 58), (vx + 106, vy + 50), (vx + 120, vy + 54), (vx + 134, vy + 40), (vx + 148, vy + 44),
           (vx + 162, vy + 28), (vx + 182, vy + 18)]
    v, i, o = smooth(pts)
    area = sh(v + [(vx + 182, vy + 64), (vx + 92, vy + 64)], i + [(0, 0), (0, 0)], o + [(0, 0), (0, 0)])
    sc.add(group([area, lgrad((0, vy + 18), (0, vy + 64), [(0, "mint", 0.35), (1, "mint", 0)])]),
           anim={"k": "fade", "t": 176, "d": 20}, nm="Área visitas")
    sc.add(group([sh(v, i, o, False), stroke("mint", 2),
                  trim(e=anim1([(160, 0), (194, 100)]))]), nm="Línea visitas")
    sc.add(group([ellipse(vx + 182, vy + 18, 6), fill("mint")]), anchor=(vx + 182, vy + 18),
           anim={"k": "pop", "t": 192, "d": 16}, nm="Punto visitas")

    # Chat
    bx, by = 248, 330
    bubble = ([] if dark else soft_shadow(bx, by, 160, 42, 14, "deep", 1.2)) + [group([rect(bx, by, 160, 42, 14), fill("white")]),
              group([poly([(bx + 146, by + 34), (bx + 162, by + 44), (bx + 150, by + 26)], True), fill("white")]),
              t_inter("¡Hola! ¿Te ayudo a reservar?", 8, bx + 12, by + 18, "navy", 600),
              t_inter("Respondemos al instante", 7, bx + 12, by + 30, "muted")]
    sc.add(bubble, anchor=(bx + 160, by + 42), anim={"k": "up", "t": 172, "dy": 8, "s": 88}, nm="Burbuja chat")
    sc.add([group([ellipse(434, 364, 30), lgrad((419, 349), (449, 379), [(0, "#2ee6b4", 1), (1, "mintdeep", 1)])]),
            icon_chat(434, 363.5, 13, "white"), group([ellipse(445, 352, 7), fill("white")]),
            group([ellipse(445, 352, 4.5), fill("mint")])],
           anchor=(434, 364), anim={"k": "pop", "t": 164}, nm="Botón chat")
    return sc


# ===================================================================== TIENDA
def plant(cx, base, s=1):
    return [leaf(cx - 9 * s, base - 30 * s, 12 * s, 26 * s, -32, "#12b886"),
            leaf(cx + 9 * s, base - 30 * s, 12 * s, 26 * s, 32, "#20c997"),
            leaf(cx, base - 36 * s, 12 * s, 30 * s, 0, "mint"),
            group([poly([(cx - 13 * s, base - 18 * s), (cx + 13 * s, base - 18 * s), (cx + 10 * s, base), (cx - 10 * s, base)], True),
                   fill("primary")]),
            group([rect(cx - 14.5 * s, base - 21 * s, 29 * s, 5 * s, 2 * s), fill("deep")])]


def mug(cx, base):
    return [group([ellipse(cx + 13, base - 15, 14), stroke("amberdeep", 3)]),
            group([rect(cx - 13, base - 28, 26, 28, 5), fill("amber")]),
            group([rect(cx - 13, base - 28, 26, 6, 3), fill("amberdeep", 0.35)]),
            group([sh([(cx - 5, base - 34), (cx - 5, base - 44)], [(0, 0), (-3, 3)], [(3, -3), (0, 0)], False),
                   sh([(cx + 4, base - 34), (cx + 4, base - 46)], [(0, 0), (-3, 3)], [(3, -3), (0, 0)], False),
                   stroke("amberdeep", 1.6, 0.6)])]


def cactus(cx, base):
    return [group([rect(cx - 6, base - 46, 12, 34, 6), fill("#20c997")]),
            group([rect(cx - 16, base - 36, 7, 16, 3.5), fill("#12b886")]),
            group([rect(cx - 13, base - 24, 9, 5, 2.5), fill("#12b886")]),
            group([rect(cx + 9, base - 40, 7, 16, 3.5), fill("#12b886")]),
            group([rect(cx + 4, base - 28, 9, 5, 2.5), fill("#12b886")]),
            group([poly([(cx - 12, base - 14), (cx + 12, base - 14), (cx + 9, base), (cx - 9, base)], True), fill("coral")])]


def scene_store():
    th = theme(False)
    sc = Scene("Bstudio - Tiendas online", False)

    def cart_icon(ax, ay):
        return [icon_cart(ax - 0.5, ay - 0.5, 11, "white", 1.4)]

    ax, ay = frame(sc, th, avatar_extra=cart_icon, url="nativa.shop")
    # Menú lateral
    sc.add(t_inter("CATEGORÍAS", 6.8, L, 101, "steel", 600, track=0.08), anim={"k": "fade", "t": 46, "d": 14}, nm="Categorías")
    cats = ["Plantas", "Macetas", "Cuidados", "Regalos", "Ofertas"]
    for k, c in enumerate(cats):
        y = 110 + k * 24
        items = []
        if k == 0:
            items.append(group([rect(L - 4, y, 80, 20, 7), fill("soft")]))
        items.append(group([ellipse(L + 5, y + 10, 5), fill(["primary", "mint", "amber", "coral", "coral"][k], 1 if k == 0 else 0.7)]))
        items.append(t_inter(c, 8.5, L + 14, y + 13, "deep" if k == 0 else "navy", 600 if k == 0 else 500))
        if c == "Ofertas":
            items += [group([rect(L + 48, y + 4, 26, 12, 6), fill("coral")]), t_inter("-20%", 6.5, L + 61, y + 12.3, "white", 700, align="center")]
        sc.add(items, anchor=(L, y + 10), anim={"k": "left", "t": 50 + k * 6}, nm=f"Categoría {c}")
    sc.add([group([rect(L - 4, 304, 82, 83, 12), lgrad((L, 304), (L + 80, 387), [(0, "mintsoft", 1), (1, "soft", 1)])]),
            icon_chat(L + 10, 322, 12, "mintdeep"), t_sora("¿Dudas?", 9.5, L + 4, 346, "navy", 600),
            t_inter("Te asesoramos", 7.5, L + 4, 358, "muted"), t_inter("por chat", 7.5, L + 4, 368, "muted")],
           anchor=(L + 37, 345), anim={"k": "up", "t": 150}, nm="Ayuda")
    # Banner
    bx, by, bw, bh = 130, T, 320, 62
    sc.add(group([rect(bx, by, bw, bh, 12), lgrad((bx, by), (bx + bw, by + bh), [(0, "mintsoft", 1), (1, "soft", 1)])]),
           anchor=(bx + bw / 2, by + bh / 2), anim={"k": "up", "t": 52}, nm="Banner")
    sc.add(t_sora("Envío gratis", 15, bx + 16, by + 25, "navy"), anchor=(bx + 16, by + 25), anim={"k": "up", "t": 62}, nm="Banner título")
    sc.add(t_inter("en pedidos desde $30", 8, bx + 16, by + 38, "muted"), anchor=(bx + 16, by + 38), anim={"k": "up", "t": 68},
           nm="Banner texto")
    sc.add([group([rect(bx + 16, by + 44, 62, 13, 6.5), fill("navy")]), t_inter("Ver ofertas", 7, bx + 47, by + 52.6, "white", 600, align="center")],
           anchor=(bx + 47, by + 50), anim={"k": "pop", "t": 76, "over": 108}, nm="Banner botón")
    for k, it in enumerate(plant(bx + bw - 44, by + bh - 4, 1.05)):
        sc.add(it, anchor=(bx + bw - 44, by + bh - 4), anim={"k": "pop", "t": 70 + k * 4, "d": 22, "over": 106}, nm=f"Planta {k}")
    # Productos
    prods = [("Monstera", "$24", "mintsoft", plant), ("Taza Aroma", "$12", "ambersoft", mug), ("Cactus mini", "$9", "coralsoft", cactus)]
    for k, (name, price, bgc, draw) in enumerate(prods):
        x, y, w, h = 130 + k * 110, 162, 100, 138
        t0 = 92 + k * 10
        sc.add([card(th, x, y, w, h, 12), group([rect(x + 6, y + 6, w - 12, 72, 8), fill(bgc)])],
               anchor=(x + w / 2, y + h / 2), anim={"k": "up", "t": t0}, nm=f"Producto {k}")
        base = y + 72
        shapes = draw(x + w / 2, base, 0.95) if draw is plant else draw(x + w / 2, base)
        sc.add(shapes, anchor=(x + w / 2, base), anim={"k": "pop", "t": t0 + 10, "d": 22, "over": 106}, nm=f"Imagen {k}")
        sc.add([t_inter(name, 8.5, x + 9, y + 94, "navy", 600), t_sora(price, 12, x + 9, y + 112, "navy"),
                group([star(x + 13, y + 124, 3.4), fill("amber")]), t_inter("4,8", 7, x + 19, y + 126.5, "muted", 600)],
               anchor=(x + 9, y + 104), anim={"k": "up", "t": t0 + 16}, nm=f"Info {k}")
        btn = [group([ellipse(x + w - 18, y + 112, 20), fill("primary")]), icon_plus(x + w - 18, y + 112, 7, "white", 1.6)]
        if k == 0:
            sc.add(btn, anchor=(x + w - 18, y + 112), nm="Botón añadir", anim={"k": "raw", "t": 0, "ks": {
                "o": anim1([(t0 + 20, 0), (t0 + 26, 100)]),
                "s": kf([(t0 + 20, [0, 0]), (t0 + 32, [112, 112], EASE_IO), (t0 + 40, [100, 100]), (170, [100, 100]),
                         (175, [82, 82], EASE_IO), (184, [100, 100])], 2)}})
        else:
            sc.add(btn, anchor=(x + w - 18, y + 112), anim={"k": "pop", "t": t0 + 20}, nm=f"Botón {k}")
    # Garantías
    for k, (lbl, w) in enumerate([("Pago seguro", 92), ("Envío en 24 h", 98), ("Devolución fácil", 110)]):
        x = 130 + [0, 100, 206][k]
        sc.add([card(th, x, 310, w, 22, 11), group([ellipse(x + 12, 321, 12), fill("mint")]), icon_check(x + 12, 321, 6, "white", 1.4),
                t_inter(lbl, 7.5, x + 22, 323.8, "navy", 600)], anchor=(x + w / 2, 321), anim={"k": "up", "t": 128 + k * 6, "dy": 6},
               nm=f"Garantía {k}")
    # Cursor que añade al carrito
    sc.add(icon_cursor(0, 0, 15, "navy"), anchor=(0, 0), nm="Cursor", anim={"k": "raw", "t": 0, "ks": {
        "o": anim1([(138, 0), (146, 100)]),
        "p": kf([(138, [330, 392]), (168, [214, 276], EASE_IO)], 2),
        "s": kf([(170, [100, 100]), (175, [86, 86], EASE_IO), (184, [100, 100])], 2)}})
    tx, ty = 236, 344
    sc.add([group([rect(tx, ty, 214, 38, 12), fill("navy")]), group([ellipse(tx + 19, ty + 19, 18), fill("mint")]),
            icon_check(tx + 19, ty + 19, 8, "navy", 1.8), t_inter("Monstera añadida", 8.5, tx + 34, ty + 17, "white", 600),
            t_inter("Total: $24", 7.2, tx + 34, ty + 28.5, "steel"), t_inter("Ver carrito", 8, tx + 202, ty + 22.5, "mint", 600, align="right")],
           anchor=(tx + 107, ty + 19), anim={"k": "up", "t": 182, "dy": 12, "s": 96}, nm="Aviso carrito")
    sc.add([group([ellipse(ax + 9, ay - 8, 12), fill("coral")]), t_inter("1", 7, ax + 9, ay - 5.4, "white", 700, align="center")],
           anchor=(ax + 9, ay - 8), anim={"k": "pop", "t": 188, "d": 18}, nm="Contador carrito")
    return sc


# ===================================================================== SOFTWARE
def scene_software(dark=True):
    th = theme(dark)
    FG, LT = ("white", "lt") if dark else ("navy", "muted")
    sc = Scene("Bstudio - Software a medida", dark)
    frame(sc, th, url="app.tuempresa.com")
    sc.add(card(th, L, T, 74, B - T, 12), anchor=(L, T + 150), anim={"k": "left", "t": 44}, nm="Menú")
    items = ["Resumen", "Ventas", "Clientes", "Inventario", "Informes"]
    for k, it in enumerate(items):
        y = T + 10 + k * 26
        sh_ = []
        if k == 0:
            sh_.append(group([rect(L + 6, y, 62, 20, 7), lgrad((L, y), (L + 68, y + 20), [(0, "primary", 1), (1, "deep", 1)])]))
        sh_.append(group([rect(L + 12, y + 6, 8, 8, 2.5), stroke("white" if k == 0 else "steel", 1.3)]))
        sh_.append(t_inter(it, 7.8, L + 25, y + 12.8, "white" if k == 0 else LT, 600 if k == 0 else 500))
        sc.add(sh_, anchor=(L + 6, y + 10), anim={"k": "left", "t": 52 + k * 6}, nm=f"Menú {it}")
    sc.add([group([ellipse(L + 16, B - 22, 18), lgrad((L + 7, B - 31), (L + 25, B - 13), [(0, "amber", 1), (1, "coral", 1)])]),
            t_inter("Laura P.", 7.5, L + 29, B - 23, FG, 600), t_inter("Admin", 6.8, L + 29, B - 13.5, "steel")],
           anchor=(L + 37, B - 22), anim={"k": "up", "t": 88}, nm="Usuario")
    kpis = [("Ventas del mes", "$12,4k", "+18%"), ("Pedidos", "384", "+9%"), ("Clientes nuevos", "1.208", "+24%")]
    for k, (lb, val, dl) in enumerate(kpis):
        x, y, w, h = 124 + k * 112, T, 102, 56
        sc.add([card(th, x, y, w, h, 12), t_inter(lb, 7.3, x + 10, y + 16, "steel"), t_sora(val, 15.5, x + 10, y + 40, FG),
                group([rect(x + w - 38, y + 29, 30, 13, 6.5), fill("mint", 0.16)]),
                t_inter(dl, 7, x + w - 23, y + 38.2, "mint", 700, align="center")],
               anchor=(x + w / 2, y + h / 2), anim={"k": "up", "t": 60 + k * 9}, nm=f"KPI {k}")
    # Gráfico de ingresos
    cx, cy, cw, ch = 124, 154, 216, 144
    sc.add([card(th, cx, cy, cw, ch, 12), t_sora("Ingresos", 10, cx + 12, cy + 19, FG, 600),
            t_inter("Últimos 6 meses", 7.2, cx + 12, cy + 30, "steel")], anchor=(cx + cw / 2, cy + ch / 2),
           anim={"k": "up", "t": 88}, nm="Gráfico")
    grid = [poly([(cx + 12, y), (cx + cw - 12, y)]) for y in (cy + 54, cy + 80, cy + 106)]
    sc.add(group(grid + [stroke(FG, 1, 0.07)]), anim={"k": "fade", "t": 98, "d": 16}, nm="Rejilla")
    months = ["Jul", "Ago", "Sep", "Oct", "Nov", "Dic"]
    xs = [cx + 22 + k * 35 for k in range(6)]
    sc.add([t_inter(m, 6.6, xs[k], cy + ch - 9, "steel", align="center") for k, m in enumerate(months)],
           anim={"k": "fade", "t": 100, "d": 16}, nm="Meses")
    ys = [cy + 112, cy + 98, cy + 104, cy + 78, cy + 84, cy + 52]
    pts = list(zip(xs, ys))
    v, i, o = smooth(pts)
    bottom = cy + 124
    area = sh(v + [(xs[-1], bottom), (xs[0], bottom)], i + [(0, 0), (0, 0)], o + [(0, 0), (0, 0)])
    sc.add(group([area, lgrad((0, cy + 50), (0, bottom), [(0, "primary", 0.45), (1, "primary", 0)])]),
           anim={"k": "fade", "t": 128, "d": 26}, nm="Área ingresos")
    sc.add(group([sh(v, i, o, False), stroke("light" if dark else "primary", 2.2), trim(e=anim1([(104, 0), (150, 100)]))]), nm="Línea ingresos")
    sc.add([group([ellipse(xs[-1], ys[-1], 14), fill("light", 0.25)]), group([ellipse(xs[-1], ys[-1], 7), fill("white")]),
            group([ellipse(xs[-1], ys[-1], 7), stroke("light", 2)])], anchor=(xs[-1], ys[-1]), anim={"k": "pop", "t": 148, "d": 18},
           nm="Punto")
    sc.add([group([rect(xs[-1] - 54, ys[-1] - 26, 46, 18, 6), fill("white" if dark else "navy")]),
            t_inter("$4.820", 8, xs[-1] - 31, ys[-1] - 14, "navy" if dark else "white", 700, align="center")], anchor=(xs[-1] - 8, ys[-1] - 17),
           anim={"k": "up", "t": 156, "dy": 6}, nm="Tooltip")
    # Dona por canal
    dx, dy_, dw, dh = 350, 154, 100, 144
    sc.add([card(th, dx, dy_, dw, dh, 12), t_sora("Canales", 10, dx + 12, dy_ + 19, FG, 600)],
           anchor=(dx + dw / 2, dy_ + dh / 2), anim={"k": "up", "t": 96}, nm="Canales")
    ccx, ccy, r = dx + 50, dy_ + 64, 24
    sc.add(group([ellipse(ccx, ccy, r * 2), stroke(FG, 8, 0.07)]), anim={"k": "fade", "t": 104, "d": 12}, nm="Dona fondo")
    segs = [(0, 52, "primary"), (53.5, 82, "mint"), (83.5, 98.5, "amber")]
    for k, (s0, s1, col) in enumerate(segs):
        t0 = 110 + k * 12
        sc.add(group([ellipse(ccx, ccy, r * 2), stroke(col, 8), trim(s=s0, e=anim1([(t0, s0), (t0 + 22, s1)]))]),
               nm=f"Dona {k}")
    sc.add(t_sora("52%", 11, ccx, ccy + 4, FG, align="center"), anchor=(ccx, ccy), anim={"k": "pop", "t": 130, "d": 18},
           nm="Dona total")
    for k, (lb, col, pc) in enumerate([("Web", "primary", "52%"), ("Tienda", "mint", "30%"), ("Redes", "amber", "18%")]):
        y = dy_ + 106 + k * 12
        sc.add([group([ellipse(dx + 15, y - 2.5, 6), fill(col)]), t_inter(lb, 7, dx + 22, y, LT),
                t_inter(pc, 7, dx + dw - 12, y, FG, 600, align="right")], anchor=(dx + 15, y),
               anim={"k": "left", "t": 136 + k * 6, "dx": -8}, nm=f"Leyenda {lb}")
    # Tabla
    tx, ty, tw, thh = 124, 306, 326, 81
    sc.add([card(th, tx, ty, tw, thh, 12), t_inter("Cliente", 6.8, tx + 12, ty + 14, "steel", 600),
            t_inter("Importe", 6.8, tx + 206, ty + 14, "steel", 600), t_inter("Estado", 6.8, tx + 264, ty + 14, "steel", 600)],
           anchor=(tx + tw / 2, ty + thh / 2), anim={"k": "up", "t": 150}, nm="Tabla")
    rows = [("Lucía Martín", "$320", "Pagado", "mint", "#9b8cff"), ("Grupo Andes", "$1.150", "Enviado", "light" if dark else "primary", "amber"),
            ("Pedro Ruiz", "$89", "Pendiente", "amber", "coral")]
    for k, (nm_, amt, st, col, avc) in enumerate(rows):
        y = ty + 32 + k * 19
        sc.add([group([ellipse(tx + 18, y - 3, 12), fill(avc)]), t_inter(nm_, 7.8, tx + 30, y, FG, 600),
                t_inter(amt, 7.8, tx + 206, y, FG, 600),
                group([rect(tx + 262, y - 10, 52, 14, 7), fill(col, 0.17)]), t_inter(st, 7, tx + 288, y - 0.5, col, 700, align="center")],
               anchor=(tx + 12, y - 3), anim={"k": "left", "t": 160 + k * 9}, nm=f"Fila {k}")
    return sc


# ===================================================================== UX/UI
def scene_ux():
    th = theme(False)
    sc = Scene("Bstudio - Diseño UX/UI", False)
    frame(sc, th, url="diseno.tuapp.com")
    # Capas
    sc.add([card(th, L, T, 84, B - T, 12), t_inter("CAPAS", 6.8, L + 10, T + 16, "steel", 600, track=0.08)],
           anchor=(L, T + 150), anim={"k": "left", "t": 44}, nm="Panel capas")
    layers = [("Inicio", 0), ("Cabecera", 1), ("Imagen", 1), ("Título", 1), ("Opciones", 1), ("Botón", 1)]
    sc.add(group([rect(L + 4, T + 34 + 5 * 20 - 13, 76, 18, 6), fill("soft")]), anim={"k": "fade", "t": 146, "d": 12},
           nm="Capa activa")
    for k, (nm_, ind) in enumerate(layers):
        y = T + 34 + k * 20
        x = L + 10 + ind * 8
        sc.add([group([rect(x, y - 7, 8, 8, 2), stroke("primary" if k == 0 else "steel", 1.2)]),
                t_inter(nm_, 7.8, x + 13, y, "deep" if k == 5 else "navy", 600 if k in (0, 5) else 500)], anchor=(x, y - 3),
               anim={"k": "left", "t": 52 + k * 5, "dx": -8}, nm=f"Capa {nm_}")
    # Estilos
    px = 368
    sc.add([card(th, px, T, 82, B - T, 12), t_inter("ESTILOS", 6.8, px + 10, T + 16, "steel", 600, track=0.08)],
           anchor=(px + 82, T + 150), anim={"k": "left", "t": 48, "dx": 12}, nm="Panel estilos")
    sc.add(t_inter("Colores", 7.3, px + 10, T + 34, "muted", 600), anim={"k": "fade", "t": 84, "d": 12}, nm="Colores")
    for k, col in enumerate(["primary", "mint", "navy", "amber"]):
        sx = px + 17 + k * 16
        sc.add([group([ellipse(sx, T + 48, 13), fill(col)]), group([ellipse(sx, T + 48, 13), stroke("white", 1.5)])],
               anchor=(sx, T + 48), anim={"k": "pop", "t": 88 + k * 5, "d": 18}, nm=f"Color {k}")
    sc.add([t_inter("Tipografía", 7.3, px + 10, T + 74, "muted", 600), t_sora("Aa", 21, px + 10, T + 104, "navy"),
            t_inter("Sora Bold", 7, px + 43, T + 96, "navy", 600), t_inter("24 px", 6.8, px + 43, T + 105, "steel")],
           anchor=(px + 10, T + 90), anim={"k": "up", "t": 106}, nm="Tipografía")
    for k, (lb, pct) in enumerate([("Espaciado", 0.62), ("Bordes", 0.4)]):
        y = T + 130 + k * 30
        sc.add([t_inter(lb, 7.3, px + 10, y, "muted", 600), bar(th, px + 10, y + 7, 62, 4)], anim={"k": "fade", "t": 116 + k * 8, "d": 12},
               nm=f"Ajuste {lb}")
        sc.add(group([rect(px + 10, y + 7, 62 * pct, 4, 2), fill("primary")]), anchor=(px + 10, y + 9),
               anim={"k": "wipe", "t": 122 + k * 8}, nm=f"Relleno {lb}")
        sc.add([group([ellipse(px + 10 + 62 * pct, y + 9, 9), fill("white")]), group([ellipse(px + 10 + 62 * pct, y + 9, 9), stroke("primary", 1.6)])],
               anchor=(px + 10 + 62 * pct, y + 9), anim={"k": "pop", "t": 140 + k * 8, "d": 16}, nm=f"Tirador {lb}")
    sc.add([group([rect(px + 10, B - 30, 62, 20, 8), lgrad((px + 10, 0), (px + 72, 0), [(0, "primary", 1), (1, "deep", 1)])]),
            t_inter("Exportar", 7.5, px + 41, B - 17, "white", 600, align="center")], anchor=(px + 41, B - 20),
           anim={"k": "pop", "t": 150, "over": 106}, nm="Exportar")
    # Pantalla de móvil
    fx, fy, fw, fh = 186, 92, 120, 291
    sc.add(soft_shadow(fx, fy, fw, fh, 18, "deep", 1.4) + [group([rect(fx, fy, fw, fh, 18), fill("white"), stroke("navy", 1, 0.1)])],
           anchor=(fx + fw / 2, fy + fh / 2), anim={"k": "up", "t": 50, "s": 92}, nm="Móvil")
    ix, iw = fx + 8, fw - 16
    sc.add([t_inter("9:41", 6.5, ix + 2, fy + 14, "navy", 600), group([rect(fx + fw - 30, fy + 9, 20, 6, 3), fill("navy")])],
           anim={"k": "fade", "t": 58, "d": 12}, nm="Estado")
    sc.add([group([ellipse(ix + 7, fy + 30, 12), lgrad((ix + 1, fy + 24), (ix + 13, fy + 36), [(0, "mint", 1), (1, "primary", 1)])]),
            t_sora("Lumo", 8, ix + 16, fy + 33, "navy"),
            group([poly([(ix + iw - 12, fy + 27), (ix + iw - 2, fy + 27)]), poly([(ix + iw - 12, fy + 31), (ix + iw - 2, fy + 31)]),
                   poly([(ix + iw - 8, fy + 35), (ix + iw - 2, fy + 35)]), stroke("navy", 1.4)])],
           anchor=(fx + fw / 2, fy + 30), anim={"k": "up", "t": 62, "dy": 6}, nm="Cabecera app")
    hy = fy + 44
    sc.add([group([rect(ix, hy, iw, 62, 10), lgrad((ix, hy), (ix + iw, hy + 62), [(0, "primary", 1), (1, "mint", 1)])]),
            group([ellipse(ix + 22, hy + 20, 16), fill("white", 0.9)]),
            group([sh([(ix, hy + 50), (ix + 40, hy + 36), (ix + iw, hy + 48), (ix + iw, hy + 62), (ix, hy + 62)],
                      [(0, 0), (-16, 0), (-24, -4), (0, 0), (0, 0)], [(14, -8), (24, 0), (0, 0), (0, 0), (0, 0)]),
                   fill("navy", 0.3)])],
           anchor=(fx + fw / 2, hy + 31), anim={"k": "up", "t": 70, "s": 92}, masks=[mask_rrect(ix, hy, iw, 62, 10)],
           nm="Imagen app")
    sc.add(t_sora("Hola, Ana", 12, ix + 1, hy + 82, "navy"), anchor=(ix, hy + 80), anim={"k": "up", "t": 80}, nm="Saludo")
    for k, w in enumerate([92, 70]):
        sc.add(bar(th, ix + 1, hy + 89 + k * 8, w, 4), anchor=(ix, hy + 91), anim={"k": "wipe", "t": 86 + k * 5}, nm=f"Texto app {k}")
    opts = [("Mis pedidos", "mint", "mintsoft"), ("Favoritos", "coral", "coralsoft")]
    for k, (lb, col, bgc) in enumerate(opts):
        y = hy + 112 + k * 30
        sc.add([group([rect(ix, y, iw, 24, 8), fill("bg")]), group([rect(ix + 5, y + 5, 14, 14, 4.5), fill(bgc)]),
                group([ellipse(ix + 12, y + 12, 5), fill(col)]), t_inter(lb, 7.8, ix + 25, y + 15, "navy", 600),
                group([poly([(ix + iw - 10, y + 9), (ix + iw - 7, y + 12), (ix + iw - 10, y + 15)]), stroke("steel", 1.3)])],
               anchor=(ix + iw / 2, y + 12), anim={"k": "up", "t": 96 + k * 8}, nm=f"Opción {lb}")
    by = fy + fh - 40
    sc.add([group([rect(ix, by, iw, 26, 10), lgrad((ix, by), (ix + iw, by), [(0, "primary", 1), (1, "deep", 1)])]),
            t_inter("Continuar", 8.5, ix + iw / 2, by + 16.3, "white", 600, align="center")], anchor=(ix + iw / 2, by + 13),
           anim={"k": "pop", "t": 112, "over": 106}, nm="Botón app")
    # Selección del botón
    sel = [group([rect(ix - 3, by - 3, iw + 6, 32, 2), stroke("primary", 1, dash=(3, 2))])]
    for hx_, hy_ in [(ix - 3, by - 3), (ix + iw + 3, by - 3), (ix - 3, by + 29), (ix + iw + 3, by + 29)]:
        sel.append(group([rect(hx_ - 2.5, hy_ - 2.5, 5, 5, 1), fill("white"), stroke("primary", 1.2)]))
    sel += [group([rect(ix - 3, by - 17, 56, 11, 3), fill("primary")]),
            t_inter("Botón 104×26", 6.2, ix + 25, by - 9.2, "white", 600, align="center")]
    sc.add(sel, anim={"k": "fade", "t": 144, "d": 10}, nm="Selección")
    sc.add([icon_cursor(0, 0, 14, "coral"), group([rect(10, 16, 24, 12, 6), fill("coral")]),
            t_inter("Ana", 6.8, 22, 24.4, "white", 600, align="center")], anchor=(0, 0), nm="Cursor",
           anim={"k": "raw", "t": 0, "ks": {"o": anim1([(122, 0), (130, 100)]),
                                            "p": kf([(122, [352, 404]), (148, [282, by + 14], EASE_IO)], 2)}})
    sc.add([group([rect(ix + iw - 56, hy + 6, 52, 14, 7), fill("mint")]), icon_check(ix + iw - 47, hy + 13, 5, "white", 1.3),
            t_inter("Aprobado", 6.5, ix + iw - 41, hy + 15.4, "white", 700)], anchor=(ix + iw - 30, hy + 13),
           anim={"k": "pop", "t": 176, "d": 20, "over": 110}, nm="Aprobado")
    return sc


# ===================================================================== MARCA
def scene_brand():
    th = theme(True)
    sc = Scene("Bstudio - Imagen de marca", True)
    frame(sc, th, url="aurora.cafe")
    lx, ly, lw, lh = L, T, 200, 148
    sc.add(group([rect(lx, ly, lw, lh, 14), lgrad((lx, ly), (lx + lw, ly + lh), [(0, "primary", 1), (0.6, "deep", 1), (1, "#0e8f8a", 1)])]),
           anchor=(lx + lw / 2, ly + lh / 2), anim={"k": "up", "t": 44, "s": 92}, nm="Logo tarjeta")
    mx, my = lx + lw / 2, ly + 60
    sc.add(group([ellipse(mx, my, 44), stroke("white", 4.5), trim(e=anim1([(58, 0), (92, 100)]))]), nm="Logo anillo")
    sc.add([leaf(mx - 6, my + 1, 10, 22, -35, "mint"), leaf(mx + 6, my - 2, 10, 24, 30, "white")], anchor=(mx, my + 8),
           anim={"k": "pop", "t": 86, "d": 22}, nm="Logo hojas")
    sc.add(t_sora("aurora", 22, mx, ly + 118, "white", align="center", track=-0.03), anchor=(mx, ly + 112),
           anim={"k": "up", "t": 94}, nm="Logo texto")
    sc.add(t_inter("CAFÉ DE ESPECIALIDAD", 6.5, mx, ly + 132, "white", 600, align="center", op=0.8, track=0.14),
           anchor=(mx, ly + 130), anim={"k": "up", "t": 100}, nm="Logo lema")
    # Paleta
    px, py, pw, ph = 251, T, 199, 148
    sc.add([card(th, px, py, pw, ph, 14), t_inter("Colores", 7.5, px + 12, py + 17, "steel", 600)], anchor=(px + pw / 2, py + ph / 2),
           anim={"k": "up", "t": 54}, nm="Paleta")
    pal = [("primary", "Azul", "#2F6BFF"), ("mint", "Menta", "#14D9A4"), ("amber", "Ámbar", "#FFB547"), ("bg", "Nube", "#F5F7FB")]
    for k, (col, nm_, hx) in enumerate(pal):
        x = px + 12 + k * 45
        sc.add(group([rect(x, py + 26, 38, 78, 9), fill(col)]), anchor=(x + 19, py + 104), anim={"k": "grow", "t": 66 + k * 6, "d": 24},
               nm=f"Color {nm_}")
        sc.add([t_inter(nm_, 7.5, x, py + 119, "white", 600), t_mono(hx, 6.2, x, py + 131, "steel")], anchor=(x, py + 124),
               anim={"k": "up", "t": 88 + k * 5, "dy": 6}, nm=f"Hex {nm_}")
    # Tipografía
    tx, ty, tw, thh = L, 246, 130, 141
    sc.add([card(th, tx, ty, tw, thh, 14), t_inter("Tipografía", 7.5, tx + 12, ty + 17, "steel", 600)],
           anchor=(tx + tw / 2, ty + thh / 2), anim={"k": "up", "t": 104}, nm="Tipografía")
    sc.add([t_sora("Aa", 38, tx + 12, ty + 70, "white"), t_inter("Sora Bold", 8, tx + 12, ty + 90, "white", 600),
            t_inter("Títulos", 7.2, tx + 12, ty + 101, "steel")], anchor=(tx + 12, ty + 70), anim={"k": "up", "t": 114}, nm="Fuente 1")
    sc.add([t_inter("Aa", 22, tx + 76, ty + 70, "lt", 500), t_inter("Inter", 8, tx + 76, ty + 90, "white", 600),
            t_inter("Textos", 7.2, tx + 76, ty + 101, "steel")], anchor=(tx + 76, ty + 70), anim={"k": "up", "t": 122}, nm="Fuente 2")
    sc.add(bar(th, tx + 12, ty + 116, 106, 4), anchor=(tx + 12, ty + 118), anim={"k": "wipe", "t": 130}, nm="Muestra 1")
    sc.add(bar(th, tx + 12, ty + 124, 78, 4), anchor=(tx + 12, ty + 126), anim={"k": "wipe", "t": 135}, nm="Muestra 2")
    # Publicación en redes
    sx, sy, sw, shh = 181, 246, 134, 141
    sc.add([card(th, sx, sy, sw, shh, 14),
            group([ellipse(sx + 16, sy + 15, 14), lgrad((sx + 9, sy + 8), (sx + 23, sy + 22), [(0, "primary", 1), (1, "mint", 1)])]),
            t_inter("aurora.cafe", 7.5, sx + 27, sy + 17.5, "white", 600)], anchor=(sx + sw / 2, sy + shh / 2),
           anim={"k": "up", "t": 118}, nm="Publicación")
    ix, iy, iw, ih = sx + 8, sy + 28, sw - 16, 76
    sc.add(group([rect(ix, iy, iw, ih, 9), lgrad((ix, iy), (ix + iw, iy + ih), [(0, "amber", 1), (1, "coral", 1)])]),
           anchor=(ix + iw / 2, iy + ih / 2), anim={"k": "up", "t": 128, "s": 90}, nm="Foto")
    sc.add([group([ellipse(ix + iw / 2, iy + ih / 2 - 4, 30), stroke("white", 3.2)]),
            leaf(ix + iw / 2 - 4, iy + ih / 2 - 3, 7, 15, -35, "white"), leaf(ix + iw / 2 + 4, iy + ih / 2 - 5, 7, 16, 30, "white", 0.85),
            t_sora("aurora", 9, ix + iw / 2, iy + ih - 10, "white", align="center")],
           anchor=(ix + iw / 2, iy + ih / 2), anim={"k": "pop", "t": 140, "d": 22, "over": 106}, nm="Foto logo")
    sc.add(icon_heart(sx + 15, sy + 122, 11, "coral"), anchor=(sx + 15, sy + 122), anim={"k": "pop", "t": 158, "d": 20, "over": 130},
           nm="Me gusta")
    sc.add([t_inter("2,4k", 7.5, sx + 24, sy + 125, "white", 600), bar(th, sx + 52, sy + 120, 70, 4)], anim={"k": "fade", "t": 162, "d": 12},
           nm="Me gusta texto")
    # Componentes
    cx, cy, cw, chh = 325, 246, 125, 141
    sc.add([card(th, cx, cy, cw, chh, 14), t_inter("Componentes", 7.5, cx + 12, cy + 17, "steel", 600)],
           anchor=(cx + cw / 2, cy + chh / 2), anim={"k": "up", "t": 132}, nm="Componentes")
    sc.add([group([rect(cx + 12, cy + 28, 101, 22, 11), lgrad((cx + 12, 0), (cx + 113, 0), [(0, "primary", 1), (1, "deep", 1)])]),
            t_inter("Pedir ahora", 8, cx + 62.5, cy + 42, "white", 600, align="center")], anchor=(cx + 62.5, cy + 39),
           anim={"k": "pop", "t": 142, "over": 106}, nm="Botón 1")
    sc.add([group([rect(cx + 12, cy + 56, 101, 22, 11), stroke("lt", 1, 0.5)]),
            t_inter("Ver carta", 8, cx + 62.5, cy + 70, "white", 600, align="center")], anchor=(cx + 62.5, cy + 67),
           anim={"k": "pop", "t": 150, "over": 106}, nm="Botón 2")
    for k, (lb, col, x, w) in enumerate([("Nuevo", "mint", cx + 12, 40), ("Oferta", "amber", cx + 58, 42)]):
        sc.add([group([rect(x, cy + 86, w, 16, 8), fill(col, 0.18)]), t_inter(lb, 7, x + w / 2, cy + 96.6, col, 700, align="center")],
               anchor=(x + w / 2, cy + 94), anim={"k": "pop", "t": 158 + k * 6, "d": 18}, nm=f"Etiqueta {lb}")
    sc.add([group([rect(cx + 12, cy + 113, 28, 15, 7.5), fill("mint")]), t_inter("Activo", 7.5, cx + 47, cy + 123.5, "steel", 500)],
           anim={"k": "fade", "t": 170, "d": 10}, nm="Interruptor")
    sc.add(group([ellipse(cx + 32.5, cy + 120.5, 11), fill("white")]), nm="Interruptor bola", anim={"k": "raw", "t": 0, "ks": {
        "o": anim1([(170, 0), (176, 100)]), "p": kf([(176, [cx + 19.5, cy + 120.5]), (194, [cx + 32.5, cy + 120.5], EASE_IO)], 2),
        "a": S([cx + 32.5, cy + 120.5])}})
    return sc


SCENES = {"web": scene_web, "development": scene_store, "software": scene_software, "support": scene_ux, "brand": scene_brand,
          # Versiones claras para las páginas de servicio, que tienen fondo claro
          "web-light": lambda: scene_web(False), "software-light": lambda: scene_software(False)}

if __name__ == "__main__":
    names = sys.argv[1:] or list(SCENES)
    for n in names:
        data = SCENES[n]().build(window_anim())
        path = f"{ROOT}/assets/lottie/feature-{n}.json"
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            json.dump(data, f, ensure_ascii=False, separators=(",", ":"))
        import os
        print(n, os.path.getsize(path) // 1024, "KB")
