"""Draw the harbor and the two calibration sheets."""
from math import cos, pi, sin
from drawing import Drawing, width

PENS = [('Midnight', '#102d40', 0.39), ('Copper', '#bd4d18', 0.42)]


def skyline(page):
    r = page.random
    use = page.use
    line = page.line
    cx = 210

    def rule(x, y, w=None):
        line((x, y), (420 - x if w is None else w, y))
    path = page.path
    arc = page.arc

    def box(x, y, a, b):
        line((x, y), (a, y), (a, b), (x, b), (x, y))

    def roof(x, y, w, top):
        a = x + w / 2
        if top == 1:
            line((x, y), (a, y - 9), (x + w, y))
            line((x + 1, y), (a, y - 7.4), (x + w - 1, y))
        elif top == 2:
            line((x + 1, y), (x + 1, y - 4), (a - 3, y - 4), (a - 3, y - 8), (a + 3, y - 8), (a + 3, y - 4), (x + w - 1, y - 4), (x + w - 1, y))
            line((a, y - 8), (a, y - 14))
            for i in range(3):
                rule(a - 2 + i * 2, y - 7, a - 2 + i * 2 + 0.1)
        elif top == 3:
            for dx in (-2.4, 2.4):
                line((a + dx, y), (a + dx, y - 9))
                line((a + dx, y), (a - dx, y - 5))
            box(a - 4, y - 11, a + 4, y - 5)
            line((a - 5, y - 11), (a, y - 14), (a + 5, y - 11))
            for j in range(7):
                line((a + j - 3, y - 11), (a + j - 3, y - 5))
        box(x, y, x + w, 130)
        rule(x - 0.5, y + 1.1, x + w + 0.5)
        rule(x, y + 2.1, x + w)
        for j in range(1, 3):
            line((x + j * 0.58, y + 2.2), (x + j * 0.58, 130))
        for i in range(int((130 - y - 2) / 6)):
            for j in range(int((w - 3) / 5.3)):
                p = x + 3.25 + j * 5.3
                q = y + 3.6 + i * 5
                use(1 if r.random() < 0.2 else 0)
                line((p, q + 2.35), (p, q), (p + 1.55, q), (p + 1.55, q + 2.35), (p, q + 2.35))
                line((p + 0.77, q), (p + 0.77, q + 2.35))
        use(0)
    use(0)
    for (i, h) in enumerate([20, 32, 22, 44, 53, 33, 22, 38, 24, 16, 22, 14, 13, 25, 37, 31, 49, 29, 45, 21, 27, 33]):
        x = 17 + 15 * i + (56 if i >= 11 else 0)
        roof(x, 130 - h, 15, [1, 3, 0, 1, 2, 0, 3, 2, 0, 3, 1, 1, 3, 1, 0, 3, 2, 0, 2, 1, 0, 3][i])
    use(0)
    rule(17, 131.5)
    for (x, y) in [(148, 68), (160, 74), (266, 65), (136, 78), (290, 76)]:
        path([(0, x - 5, y), (1, x - 2, y - 0.7), (0, x, y + 2), (1, x + 1.2, y - 0.7), (0, x + 5, y - 1.5)])
    use(1)
    arc(210, 110, 20, 20, pi, 2 * pi, 90)
    for i in range(21):
        a = pi + i * pi / 20
        l = min(45 if i % 2 == 0 else 35, 25 / max(0.01, abs(cos(a))))
        line(*[(210 + d * cos(a), 110 + d * sin(a)) for d in (22, l)])
    for i in range(11):
        w = 25 - i * 1.7
        x = cx + r.uniform(-2, 2)
        rule(x - w, 110 + i * 1.8, x + w)
    use(0)


def first_light():
    page = Drawing(PENS)
    use = page.use
    line = page.line
    cx = 210

    def rule(x, y, w=None):
        line((x, y), (420 - x if w is None else w, y))
    txt = page.text
    arc = page.arc
    curve = page.curve

    def label(s, x, y, h=3.2, track=1.1, sl=0):
        txt(s, y, h, x - width(s, h, track) / 2, track, sl)

    def star(x, y, s):
        line(*[(x + cos(i * pi / 4) * s * (1 if i % 2 == 0 else 0.25), y + sin(i * pi / 4) * s * (1 if i % 2 == 0 else 0.25)) for i in range(9)])

    def diamond(x, y, s):
        line((x, y - s), (x + s * 0.66, y), (x, y + s), (x - s * 0.66, y), (x, y - s))
    for x in [17, 403]:
        for y in [17, 280]:
            use(0)
            arc(x, y, 3, 3)
            use(1)
            line((x - 1.9, y), (x + 1.9, y))
            line((x, y - 1.9), (x, y + 1.9))
    use(0)
    label('THE MORNING PRESS', cx, 42, 16.25, 1.15, 0)
    label('HARBOR', 44, 37, 4.25, 1.25)
    label('PROOF EDITION', 372, 37, 4.25, 1.25)
    use(1)
    label('THE FIRST IMPRESSION', cx, 18, 3.4, 1.8)
    for (a, b) in [(26, 166), (254, 394)]:
        rule(a, 17, b)
    rule(17, 51)
    use(0)
    rule(17, 53)
    skyline(page)
    label('A NOTE FOR EACH READER', 126, 148, 4.5, 1.55)
    label('FINE DETAIL', 324, 148, 4.5, 1.55)
    use(1)
    rule(17, 154, 236)
    rule(249, 154, 403)
    line((242.5, 140), (242.5, 259))
    use(0)
    notes = [('Rowan', 'How many bells rang on the ferry?'), ('Mira', 'Who paid for the morning songs?'), ('Pip', 'Follow the thread across the map.'), ('Sol', 'Draw a clock with a kite for a hand.'), ('Bea', 'Find a tiny orchestra at home.')]
    for (i, (name, body)) in enumerate(notes):
        y = 172 + i * 20
        txt(name, y, 7.05, 20, 0.05, 0.2)
        txt(body, y, 5.95, 82, 0.025, 0.13)
        use(1)
        diamond(73, y - 2.55, 1.35)
        use(0)
    for j in range(3):
        x = 275 + 50 * j
        use(0)
        curve(lambda u: (x + (1 + u * 17) * cos(u * pi * 2 * [6, 12, 20][j]), 184 + (1 + u * 17) * sin(u * pi * 2 * [6, 12, 20][j])), [250, 550, 950][j])
        use(1)
        star(x, 184, 0.95)
        label(['6 turns', '12 turns', '20 turns'][j], x, 211, 3.8, 0.35, 0.05)
    use(0)
    for i in range(4):
        x = 268 + 38 * i
        d = [1.5, 1, 0.7, 0.5][i]
        for j in range(13):
            line((x + (j - 6) * d, 222), (x + (j - 6) * d, 239))
        use(1)
        label(['1.5 mm', '1.0 mm', '0.7 mm', '0.5 mm'][i], x, 251, 3.9, 0.3)
        use(0)
    rule(17, 263)
    use(1)
    rule(17, 265)
    label('A3   /   420 x 297 mm', 74, 280, 4, 0.65)
    label('INK PROOF   /   01', 345, 280, 4, 0.65)
    use(0)
    rule(160, 276, 260)
    for i in range(11):
        line((160 + i * 10, 276), (160 + i * 10, 276 - (4 if i % 5 == 0 else 2)))
    label('100 mm', cx, 282.5, 3.6, 0.6)
    return page


def pen_trial():
    specs = [('Micron 03', 'BLACK   /   0.35 mm', '#22272c', 0.35), ('Micron 01', 'BLACK   /   0.25 mm', '#22272c', 0.25), ('Micron 05', 'BLACK   /   0.45 mm', '#22272c', 0.45), ('Micron 05', 'BLUE BLACK   /   0.45 mm', '#173758', 0.45), ('Micron 05', 'BROWN   /   0.45 mm', '#90452b', 0.45), ('Preppy 03', 'BLUE BLACK   /   FINE', '#29405e', 0.32)]
    page = Drawing([(model + ' ' + tone.split('   /')[0], color, size) for (model, tone, color, size) in specs])
    txt = page.text
    line = page.line
    r = page.random
    for (i, (model, tone, color, weight)) in enumerate(specs):
        page.use(i)
        if i == 0:
            txt('THE MORNING PRESS', 25, 7.6, 15, 2.1, 0)
            txt('A3   /   SIX PEN TRIAL', 24, 4.6, 316, 0.85, 0)
            line((15, 31), (405, 31))
            for (text, x) in [('PEN', 15), ('HANDWRITING', 94), ('SPACING IN MM', 266), ('CURVES', 350), ('DRY TIME', 382)]:
                txt(text, 42, 3.35, x, 0.55, 0)
            line((15, 260), (405, 260))
            txt('Circle your favorite. Try the same paper again tomorrow. Look for skips, closed loops and ink showing through.', 274, 4.05, 15, 0.05, 0.12)
            txt('Line spacing is measured from center to center. Record the first clean dry time in seconds.', 284, 3.6, 15, 0.05, 0.12)
        y = 65 + 35 * i
        txt(model, y, 6.8, 15, 0, 0.03)
        txt(tone, y + 9, 3.3, 15, 0.35, 0)
        r.seed(721)
        txt('Five foxes cross the quiet bridge.', y - 4, 6.3, 94, 0.04, 0.16)
        txt('At dawn, the city belongs to us.   0123456789', y + 7, 4.2, 94, 0.05, 0.14)
        for (j, gap) in enumerate([1.0, 0.7, 0.5, 0.4]):
            x = 271 + j * 18
            for a in range(9):
                line((x + (a - 4) * gap, y - 9), (x + (a - 4) * gap, y + 2))
            txt(f'{gap:.1f}', y + 10, 3.15, x - 3, 0, 0)

        def flower(t):
            q = 6.9 + 3.45 * cos(9 * t)
            return (358 + q * cos(t), y + q * sin(t))
        line(*[flower(2 * pi * k / 360) for k in range(361)])
        line(*[(358 + (0.4 + 4.5 * k / 240) * cos(8 * pi * k / 240), y + (0.4 + 4.5 * k / 240) * sin(8 * pi * k / 240)) for k in range(241)])
        for (j, t) in enumerate([5, 15, 30]):
            x = 383 + 8 * j
            txt(str(t), y + 10, 2.7, x - 1.5, 0, 0)
            line((x, y - 6), (x, y + 3), (x + 1, y - 6), (x + 1, y + 3))
    return page
