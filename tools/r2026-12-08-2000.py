"""2026-12-08 8 PM owner reel: 'Aaj din bhar kitni baar suna... kitne log aage hain?'
End-of-day 'AAJ KA SCORE' hand tally clicker already ticking in frame 1 (each click = one more 'kitne log aage hain?')
-> scissors stuck mid-cut + 'THAK GAYE' stamp while clicker keeps going -> QR poster on salon wall
-> customer token from home + LIVE aage 3/2 -> scissors snipping fast, clicker quiet: 'Sawaal kam, kaanchi tez!'
-> logo + DM JOIN, kisi bhi shehar se.
Reuses helpers from earlier renderers (r2026-11-26-1600.py ... r2026-12-05-2000.py).
Usage: python3 r2026-12-08-2000.py frames OUTDIR [timing.json] | python3 r2026-12-08-2000.py render out.mp4 [timing.json]
"""
import sys, json, math, subprocess, importlib.util, os
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__))
def _load(name, fn):
    s = importlib.util.spec_from_file_location(name, f'{HERE}/{fn}'); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
L = _load('lib', 'r2026-11-26-1600.py'); L2 = _load('lib2', 'r2026-11-28-2000.py'); L3 = _load('lib3', 'r2026-11-30-2000.py')
L4 = _load('lib4', 'r2026-12-01-2000.py'); L5 = _load('lib5', 'r2026-12-02-2000.py'); L6 = _load('lib6', 'r2026-12-03-2000.py')
W, H, FPS, Y, INK, WH, GREY, F = L.W, L.H, L.FPS, L.Y, L.INK, L.WH, L.GREY, L.F
pop, ctext, logo, phone, bubble, captions = L.pop, L.ctext, L.logo, L.phone, L.bubble, L.captions
stripes, yellow = L2.stripes, L2.yellow
counter = L3.counter
house, badge = L4.house, L5.badge
wall_poster, token_screen = L6.wall_poster, L6._token
RED = (226, 64, 64); GREEN = (40, 160, 80); LG = (205, 210, 220); STEEL = (150, 158, 172)

LINES = [
    "Aaj din bhar|kitni baar suna...|kitne log aage hain?",
    "Haath mein kaanchi...|aur jawab dete dete|thak gaye.",
    "Simple fix:|salon ki wall pe ek QR.",
    "Customer token le,|ghar se bhi... phone pe live|dekhe aage kitne log.",
    "Sawaal kam,|kaanchi tez!",
    "Salon owner?|DM karo JOIN...|kisi bhi shehar se!",
]
DEFAULT_T = [[0.0, 3.2], [3.2, 6.0], [6.0, 8.2], [8.2, 11.8], [11.8, 13.8], [13.8, 17.2]]

def groups(T):
    out = []
    for li, (line, (a, b)) in enumerate(zip(LINES, T)):
        gs = line.split('|'); tot = sum(len(g) + 3 for g in gs); t = a
        for g in gs:
            dt = (b - a) * (len(g) + 3) / tot; out.append((t, t + dt, g, li)); t += dt
    return out

def clicker(d, cx, cy, r, n, pressed=False, dark=True):
    """hand tally counter: steel ring, white 3-digit window, push button on top, finger loop on right"""
    ring = WH if dark else INK
    # finger loop
    d.ellipse((cx + r * 0.78, cy - r * 0.28, cx + r * 1.32, cy + r * 0.28), outline=STEEL, width=int(r * 0.09))
    # push button
    by = cy - r * (0.98 if pressed else 1.1)
    d.rounded_rectangle((cx - r * 0.16, by - r * 0.18, cx + r * 0.16, cy - r * 0.8), int(r * 0.05), fill=Y, outline=ring, width=6)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=STEEL, outline=ring, width=10)
    d.ellipse((cx - r * 0.86, cy - r * 0.86, cx + r * 0.86, cy + r * 0.86), fill=LG)
    ww, wh = r * 1.2, r * 0.5
    d.rounded_rectangle((cx - ww / 2, cy - wh / 2, cx + ww / 2, cy + wh / 2), int(r * 0.06), fill=INK)
    cw = (ww - r * 0.12) / 3
    for i, ch in enumerate(f'{n:03d}'):
        x0 = cx - ww / 2 + r * 0.06 + i * cw
        d.rectangle((x0 + 4, cy - wh / 2 + r * 0.05, x0 + cw - 4, cy + wh / 2 - r * 0.05), fill=WH)
        ctext(d, ch, x0 + cw / 2, cy, F(int(r * 0.36)), RED if i == 2 and pressed else INK)
    # small reset knob
    d.ellipse((cx - r * 0.09, cy + r * 0.48, cx + r * 0.09, cy + r * 0.66), fill=STEEL, outline=ring, width=4)

def scissors(img, cx, cy, s, ang, col=INK, ring=None):
    """open scissors pointing up; ang = half-opening in degrees"""
    ring = ring or col
    lay = Image.new('RGBA', (600, 900), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    px, py = 300, 470
    for sgn in (-1, 1):
        a = math.radians(sgn * ang)
        def rot(x, y):  # rotate point (x,y) relative to pivot
            return (px + x * math.cos(a) - y * math.sin(a), py + x * math.sin(a) + y * math.cos(a))
        blade = [rot(-24 * sgn, 30), rot(26 * sgn, 30), rot(10 * sgn, -400), rot(-6 * sgn, -400)]
        d.polygon(blade, fill=col)
        hx, hy = rot(70 * sgn, 230)
        d.line([rot(0, 30), (hx, hy)], fill=col, width=34)
        d.ellipse((hx - 80, hy - 80, hx + 80, hy + 80), outline=ring, width=30)
    d.ellipse((px - 20, py - 20, px + 20, py + 20), fill=Y)
    lay = lay.resize((max(1, int(600 * s)), max(1, int(900 * s))), Image.BILINEAR)
    img.alpha_composite(lay, (int(cx - lay.width / 2), int(cy - lay.height / 2)))

def stamp(img, txt, cx, cy, s, ang=-10):
    if s < 0.05: return
    lay = Image.new('RGBA', (820, 300), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle((20, 20, 800, 280), 40, outline=RED, width=20)
    ctext(d, txt, 410, 150, F(130), RED)
    lay = lay.resize((max(1, int(820 * s)), max(1, int(300 * s))), Image.BILINEAR).rotate(ang, resample=Image.BICUBIC, expand=True)
    img.alpha_composite(lay, (int(cx - lay.width / 2), int(cy - lay.height / 2)))

TICK = 0.2
QPOS = [(290, 440), (790, 470), (250, 1095), (830, 1105)]

def frame(t, T, G):
    img = Image.new('RGBA', (W, H), INK + (255,)); d = ImageDraw.Draw(img)
    s1, s2, s3, s4, s5, s6 = [a for a, b in T]
    if t < s2:  # HOOK: clicker on screen in frame 1, ticking up
        stripes(d)
        ctext(d, "AAJ KA SCORE", W / 2, 250, F(116), Y, 6)
        ticks = int(t / TICK); n = 38 + ticks; pressed = (t % TICK) < 0.08
        for j in range(max(0, ticks - 2), ticks + 1):  # last 3 question bubbles
            x, y = QPOS[j % len(QPOS)]
            bubble(img, "Kitne log aage hain?", x, y, 0.8 * min(1, pop((t - j * TICK) / 0.15)), dark=(j % 2 == 1), fs=46)
        d = ImageDraw.Draw(img)
        clicker(d, W / 2, 800, 250, n, pressed)
        ctext(d, "baar suna:", W / 2, 1255, F(58), WH)
        ctext(d, '"Kitne log aage hain?"', W / 2, 1330, F(58), Y)
    elif t < s3:  # PROBLEM: scissors stuck, clicker keeps going
        stripes(d); k = t - s2
        ctext(d, "KAAM RUKA, JAWAB CHALU", W / 2, 250, F(72), Y)
        scissors(img, W / 2 - 120, 820, 0.95, 24, col=WH, ring=WH)
        d = ImageDraw.Draw(img)
        ticks = int(t / TICK); n = 38 + ticks; pressed = (t % TICK) < 0.08
        clicker(d, 800, 600, 120, n, pressed)
        bubble(img, "Kitna time?", 780, 900, 0.75 * min(1, pop(k / 0.25)), fs=46)
        bubble(img, "Mera number kab?", 760, 1090, 0.75 * min(1, pop((k - 0.5) / 0.25)) if k > 0.5 else 0, dark=True, fs=46)
        stamp(img, "THAK GAYE", W / 2, 1260, pop((k - 1.3) / 0.3) if k > 1.3 else 0)
    elif t < s6:  # SOLUTION on yellow
        d = yellow(img)
        logo(img, 'i', 170, 140, 250)
        if t < s4:  # QR on the wall
            k = t - s3
            ctext(d, "Wall pe ek QR", W / 2 + 70, 250, F(72), INK)
            d.rectangle((0, 420, W, 1330), fill=(236, 226, 205))
            for yy in range(480, 1330, 110): d.line([(0, yy), (W, yy)], fill=(222, 210, 186), width=4)
            wall_poster(d, W / 2, 870, max(0.05, min(1.08, pop(k / 0.35))))
        elif t < s5:  # token from home -> LIVE count
            k = t - s4; dur = s5 - s4
            if k < dur * 0.42:
                ctext(d, "Ghar se token", W / 2 + 70, 250, F(68), INK)
                phone(img, W / 2 - 150, 860, 0.92, token_screen(k))
                ss = max(0.05, min(1, pop((k - 0.25) / 0.3))) if k > 0.25 else 0.05
                house(d, 830, 800, 1.2 * ss)
                ctext(d, "No app", 830, 1010, F(int(56 * ss)), INK)
                ctext(d, "download", 830, 1070, F(int(56 * ss)), INK)
            else:
                kk = k - dur * 0.42; seg = (dur * 0.58) / 2; n = 3 if kk < seg else 2
                ctext(d, "LIVE: aage kitne log", W / 2 + 70, 250, F(62), INK)
                phone(img, W / 2, 860, 0.92, counter(n, kk, seg, "Token #18"))
        else:  # scissors snipping fast, clicker quiet
            k = t - s5
            ctext(d, "Sawaal kam,", W / 2 + 70, 250, F(70), INK)
            ang = 6 + 20 * abs(math.sin(k * 14))
            scissors(img, W / 2 - 110, 860, 1.0, ang, col=INK, ring=INK)
            d = ImageDraw.Draw(img)
            clicker(d, 820, 620, 110, 38 + int(s5 / TICK) // 3, False, dark=False)
            ctext(d, "shaant", 820, 790, F(44), INK)
            badge(d, "kaanchi tez!", W / 2, 1290, pop((k - 0.3) / 0.3) if k > 0.3 else 0, fill=GREEN, fs=70)
    else:  # CTA
        k = t - s6
        stripes(d)
        logo(img, 'y', max(1, int(330 * pop(k / 0.4))), W / 2, 380)
        if k > 0.2:
            ctext(d, "Salon owner?", W / 2, 640, F(int(70 * min(1, pop((k - .2) / .3)))), WH)
        if k > 0.5:
            ps = pop((k - .5) / .35); bw, bh = 820 * ps, 190 * ps
            d.rounded_rectangle((W / 2 - bw / 2, 800 - bh / 2, W / 2 + bw / 2, 800 + bh / 2), int(60 * ps) + 1, fill=Y)
            ctext(d, 'DM "JOIN"', W / 2, 800, F(max(10, int(96 * ps))), INK)
        if k > 1.1:
            s_ = min(1, pop((k - 1.1) / .3))
            ctext(d, "Kisi bhi shehar se", W / 2, 975, F(int(64 * s_)), Y)
        if k > 1.8:
            ctext(d, "@salonqueueapp", W / 2, 1080, F(48, False), WH)
    captions(img, t, G)
    return img.convert('RGB')

if __name__ == '__main__':
    T = DEFAULT_T; VO = None; GT = None
    if len(sys.argv) > 3:
        cfg = json.load(open(sys.argv[3])); T = cfg['T']; GT = cfg.get('G'); VO = cfg.get('vo')
    G = groups(T); DUR = T[-1][1] + 1.0
    if GT:
        assert len(GT) == len(G), (len(GT), len(G))
        G = [(a, b, g[2], g[3]) for (a, b), g in zip(GT, G)]
    if sys.argv[1] == 'frames':
        S = [a for a, b in T]
        for tt in [0.0, 1.5, S[1] + 0.3, S[1] + 2.0, S[2] + 1.2, S[3] + 0.8, S[3] + 2.6, S[4] + 1.0, S[5] + 0.1, S[5] + 2.5]:
            frame(tt, T, G).save(f'{sys.argv[2]}/g_{tt:05.2f}.png')
    else:
        out = sys.argv[2]; sp = os.path.dirname(os.path.abspath(out))
        L.music(DUR, f'{sp}/music.wav')
        tmp = f'{sp}/video_tmp.mp4'
        p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                              '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
        for i in range(int(DUR * FPS)):
            p.stdin.write(frame(i / FPS, T, G).tobytes())
        p.stdin.close(); assert p.wait() == 0
        if VO:
            subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', tmp, '-i', VO, '-i', f'{sp}/music.wav',
                            '-filter_complex', '[2:a]volume=0.13,aresample=48000[m];[1:a]aresample=48000,apad[v];[v][m]amix=inputs=2:duration=shortest:normalize=0[a]',
                            '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-t', str(DUR), '-movflags', '+faststart', out], check=True)
            print('done vo', DUR); sys.exit()
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', tmp, '-i', f'{sp}/music.wav', '-map', '0:v', '-map', '1:a',
                        '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-filter:a', 'volume=0.6', '-shortest', '-movflags', '+faststart', out], check=True)
        print('done', DUR)
