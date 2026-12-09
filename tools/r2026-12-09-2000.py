"""2026-12-09 8 PM customer reel: 'Itni thand mein... salon ki line?'
Winter night, snow, shivering guy with scarf outside salon + thermometer -> bench full + 'Thithurte hue!' ->
guy under razai on sofa taps link -> Token #5 'Razai se hi!' -> LIVE aage 4..1 + chai -> chair 'Seedha kursi pe!' ->
logo + token link bio mein + unhe batao.
Usage: python3 r2026-12-09-2000.py frames OUTDIR [timing.json] | python3 r2026-12-09-2000.py render out.mp4 [timing.json]
"""
import sys, json, math, subprocess, importlib.util, os
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__))
def _load(name, fn):
    s = importlib.util.spec_from_file_location(name, f'{HERE}/{fn}'); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
L = _load('lib', 'r2026-11-26-1600.py'); L2 = _load('lib2', 'r2026-11-28-2000.py'); L3 = _load('lib3', 'r2026-11-30-2000.py')
L4 = _load('lib4', 'r2026-12-02-2000.py'); L5 = _load('lib5', 'r2026-12-04-2000.py'); L6 = _load('lib6', 'r2026-12-05-2000.py')
W, H, FPS, Y, INK, WH, GREY, F = L.W, L.H, L.FPS, L.Y, L.INK, L.WH, L.GREY, L.F
pop, ctext, logo, phone, bubble, person, captions = L.pop, L.ctext, L.logo, L.phone, L.bubble, L.person, L.captions
stripes, yellow, chair, chai = L2.stripes, L2.yellow, L2.chair, L2.chai
cen, counter, browser = L3.cen, L3.counter, L3.browser
bench, badge = L4.bench, L4.badge
salon_icon, office = L5.salon_icon, L5.office
moon = L6.moon
RED = (226, 64, 64); GREEN = (40, 160, 80); BLUE = (70, 110, 190); ICE = (170, 215, 245)

LINES = [
    "Itni thand mein...|salon ki line?",
    "Ek ghanta bench pe...|thithurte hue!",
    "Smart tareeka:|razai mein baithe-baithe|token lo.",
    "Phone pe live dekho...|aage kitne log.",
    "Aage 1 bacha? Tab niklo...|seedha kursi pe!",
    "Token link bio mein.|Aapka salon list pe nahi?|Unhe batao!",
]
DEFAULT_T = [[0.0, 2.6], [2.6, 5.0], [5.0, 8.0], [8.0, 10.6], [10.6, 13.3], [13.3, 17.1]]

def groups(T):
    out = []
    for li, (line, (a, b)) in enumerate(zip(LINES, T)):
        gs = line.split('|'); tot = sum(len(g) + 3 for g in gs); t = a
        for g in gs:
            dt = (b - a) * (len(g) + 3) / tot; out.append((t, t + dt, g, li)); t += dt
    return out

FLAKES = [((i * 137) % 1080, (i * 251) % 1920, 6 + (i * 7) % 9, 60 + (i * 31) % 90) for i in range(46)]
def snow(d, t, col=WH, top=0, bot=1920):
    for x, y, r, sp in FLAKES:
        yy = top + (y + t * sp * 2) % (bot - top); xx = x + 18 * math.sin(t * 1.5 + y)
        d.ellipse((xx - r, yy - r, xx + r, yy + r), fill=col)

def flake(d, cx, cy, r, col=WH, w=8):
    for i in range(3):
        a = i * math.pi / 3
        dx, dy = math.cos(a) * r, math.sin(a) * r
        d.line([(cx - dx, cy - dy), (cx + dx, cy + dy)], fill=col, width=w)

def cold_guy(d, cx, cy, s, t, col=WH, shiver=True):
    x = cx + (math.sin(t * 55) * 5 * s if shiver else 0)
    person(d, x, cy, s, col)
    d.rounded_rectangle((x - 34 * s, cy - 44 * s, x + 34 * s, cy - 24 * s), int(9 * s), fill=RED)  # scarf
    d.rectangle((x + 10 * s, cy - 30 * s, x + 26 * s, cy + 10 * s), fill=RED)
    d.pieslice((x - 28 * s, cy - 100 * s, x + 28 * s, cy - 50 * s), 180, 360, fill=BLUE)  # woolly cap
    d.ellipse((x - 9 * s, cy - 112 * s, x + 9 * s, cy - 94 * s), fill=WH)

def thermo(d, cx, cy, s, lvl):
    d.rounded_rectangle((cx - 22 * s, cy - 170 * s, cx + 22 * s, cy + 60 * s), int(22 * s), fill=WH, outline=INK, width=int(5 * s))
    d.ellipse((cx - 42 * s, cy + 30 * s, cx + 42 * s, cy + 114 * s), fill=BLUE, outline=INK, width=int(5 * s))
    top = cy + 60 * s - lvl * 200 * s
    d.rectangle((cx - 10 * s, top, cx + 10 * s, cy + 50 * s), fill=BLUE)

def razai(d, cx, cy, s):
    """guy on sofa under a quilt, only head + one arm out"""
    d.rounded_rectangle((cx - 260 * s, cy - 60 * s, cx + 260 * s, cy + 140 * s), int(40 * s), fill=(150, 90, 60))  # sofa
    d.rounded_rectangle((cx - 300 * s, cy - 120 * s, cx - 210 * s, cy + 140 * s), int(30 * s), fill=(130, 75, 50))
    d.ellipse((cx - 175 * s, cy - 250 * s, cx - 55 * s, cy - 130 * s), fill=WH)  # head
    d.pieslice((cx - 180 * s, cy - 262 * s, cx - 50 * s, cy - 160 * s), 180, 360, fill=BLUE)
    d.ellipse((cx - 128 * s, cy - 282 * s, cx - 102 * s, cy - 256 * s), fill=WH)
    d.ellipse((cx - 98 * s, cy - 200 * s, cx - 86 * s, cy - 188 * s), fill=INK); d.ellipse((cx - 140 * s, cy - 200 * s, cx - 128 * s, cy - 188 * s), fill=INK)
    d.rounded_rectangle((cx - 220 * s, cy - 120 * s, cx + 230 * s, cy + 90 * s), int(60 * s), fill=RED)  # quilt
    for i in range(1, 5):
        x = cx - 220 * s + i * 90 * s; d.line([(x, cy - 110 * s), (x, cy + 80 * s)], fill=(190, 45, 45), width=max(2, int(5 * s)))
    d.line([(cx - 210 * s, cy - 15 * s), (cx + 220 * s, cy - 15 * s)], fill=(190, 45, 45), width=max(2, int(5 * s)))

def alarm(d, cx, cy, r, t, hh=7, mm=0, ring=True, rim=Y):
    sh = math.sin(t * 40) * 6 if ring else 0
    cx += sh
    for side in (-1, 1):  # bells
        bx = cx + side * r * 0.62; by = cy - r * 0.9
        d.pieslice((bx - r * 0.38, by - r * 0.38, bx + r * 0.38, by + r * 0.38), 180, 360, fill=rim)
        d.line([(cx + side * r * 0.55, cy + r * 0.85), (cx + side * r * 0.8, cy + r * 1.15)], fill=rim, width=int(r * 0.1))
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=WH, outline=rim, width=int(r * 0.12))
    for i in range(12):
        a = i / 12 * 2 * math.pi
        d.line([(cx + math.sin(a) * r * .72, cy - math.cos(a) * r * .72), (cx + math.sin(a) * r * .84, cy - math.cos(a) * r * .84)], fill=INK, width=max(3, int(r * 0.04)))
    ha = (hh % 12 + mm / 60) / 12 * 2 * math.pi; ma = mm / 60 * 2 * math.pi
    d.line([(cx, cy), (cx + math.sin(ha) * r * .45, cy - math.cos(ha) * r * .45)], fill=INK, width=int(r * 0.1))
    d.line([(cx, cy), (cx + math.sin(ma) * r * .68, cy - math.cos(ma) * r * .68)], fill=RED, width=int(r * 0.06))
    d.ellipse((cx - r * .08, cy - r * .08, cx + r * .08, cy + r * .08), fill=INK)
    if ring:
        for side in (-1, 1):
            for j in range(3):
                a0 = -60 + j * 30
                x = cx + side * r * 1.45; y = cy - r * 0.6 + j * r * 0.5
                d.line([(x, y), (x + side * r * 0.3, y - r * 0.12 + j * r * 0.12)], fill=WH, width=int(r * 0.07))

def token_screen(k):
    def content(dd, Lr, pw, ph):
        cen(dd, "Aapka token", pw / 2, 200, F(48), GREY)
        sc = pop(k / 0.3); f = F(max(10, int(190 * sc)))
        b = dd.textbbox((0, 0), "#5", font=f); dd.text((pw / 2 - (b[2] + b[0]) / 2, 420 - (b[3] + b[1]) / 2), "#5", font=f, fill=INK)
        dd.rounded_rectangle((90, 580, pw - 90, 660), 40, fill=GREEN); cen(dd, "Confirmed", pw / 2, 590, F(44), WH)
        cen(dd, "No app download", pw / 2, 720, F(36, False), GREY)
    return content

def frame(t, T, G):
    img = Image.new('RGBA', (W, H), INK + (255,)); d = ImageDraw.Draw(img)
    s1, s2, s3, s4, s5, s6 = [a for a, b in T]
    if t < s2:  # HOOK
        snow(d, t, (225, 235, 250))
        ctext(d, "ITNI THAND...", W / 2, 230, F(108), ICE, 6)
        flake(d, 150, 380, 44, ICE, 9); flake(d, 600, 400, 36, ICE, 8)
        salon_icon(d, 300, 640, 1.25)
        thermo(d, 900, 640, 1.0, 0.25)
        sc = 2.3 * (0.85 + 0.15 * pop(t / 0.3))
        for i, xx in enumerate([360, 560, 760]):
            cold_guy(d, xx, 1020, sc * (1 if i == 1 else 0.9), t + i)
        badge(d, "Salon ki line?", W / 2, 1200, 0.85 + 0.15 * pop(t / 0.35) + 0.03 * math.sin(t * 9), fill=BLUE)
    elif t < s3:  # PROBLEM
        stripes(d); snow(d, t, (225, 235, 250)); k = t - s2; dur = s3 - s2
        ctext(d, "EK GHANTA...", W / 2, 230, F(100), ICE, 6, INK)
        alarm(d, 300, 540, 140, t, 6, min(59, int(k / dur * 60)), ring=False, rim=RED)
        thermo(d, 800, 560, 0.9, 0.25 - 0.15 * min(1, k / dur))
        for i in range(7):
            cold_guy(d, 160 + i * 128, 1020, 1.15, t + i * 0.7)
        d.rounded_rectangle((90, 1060, 990, 1100), 16, fill=(120, 90, 60))
        for x in (150, 930): d.rectangle((x - 14, 1100, x + 14, 1170), fill=(120, 90, 60))
        if k > dur * 0.35:
            badge(d, "Thithurte hue! 🥶".replace(' 🥶', ''), W / 2, 1290, pop((k - dur * 0.35) / 0.25) * 0.95 + 0.03 * math.sin(t * 12))
    elif t < s6:  # SOLUTION on yellow
        d = yellow(img)
        logo(img, 'i', 170, 140, 250)
        if t < s4:  # razai + link -> token
            k = t - s3; dur = s4 - s3
            ctext(d, "Razai se hi!" if k > dur * 0.5 else "Smart tareeka:", W / 2 + 70, 250, F(70), INK)
            razai(d, 320, 1130, 1.05 * max(0.05, min(1, pop(k / 0.3))))
            if k < dur * 0.5:
                phone(img, 770, 760, 0.62 + 0.1 * pop(k / 0.3), browser(k, k > dur * 0.3))
            else:
                phone(img, 770, 760, 0.72, token_screen(k - dur * 0.5))
        elif t < s5:  # live counter
            k = t - s4; dur = s5 - s4
            seg = dur / 4; n = max(1, 4 - int(k / seg))
            ctext(d, "LIVE: aage kitne log", W / 2 + 70, 250, F(62), INK)
            razai(d, 320, 1130, 1.05)
            d.ellipse((620, 1180, 900, 1235), fill=(225, 175, 10)); chai(d, 760, 1130)
            phone(img, 770, 720, 0.62, counter(n, k, seg, "Token #5"))
        else:  # chair
            k = t - s5; dur = s6 - s5
            ctext(d, "Seedha kursi pe!", W / 2 + 70, 250, F(68), INK)
            salon_icon(d, W / 2, 560, 0.95)
            chair(d, W / 2, 1000, 1.4 * max(0.05, min(1, pop(k / 0.3))))
            if k > 0.2: cold_guy(d, W / 2, 830, 1.7 * max(0.05, min(1, pop((k - 0.2) / 0.3))), t, WH, shiver=False)
            badge(d, "Zero thand, zero wait!", W / 2, 1290, pop((k - 0.35) / 0.3) if k > 0.35 else 0, fill=GREEN, fs=58)
    else:  # CTA
        k = t - s6
        stripes(d); snow(d, t, (60, 66, 84))
        logo(img, 'y', max(1, int(330 * pop(k / 0.4))), W / 2, 380)
        if k > 0.2:
            ps = pop((k - .2) / .35); bw, bh = 900 * ps, 180 * ps
            d.rounded_rectangle((W / 2 - bw / 2, 680 - bh / 2, W / 2 + bw / 2, 680 + bh / 2), int(60 * ps) + 1, fill=Y)
            ctext(d, "Token link bio mein", W / 2, 680, F(max(10, int(72 * ps))), INK)
        if k > 1.0:
            s_ = min(1, pop((k - 1.0) / .3))
            ctext(d, "Aapka salon list pe nahi?", W / 2, 880, F(int(58 * s_)), WH)
            ctext(d, "Unhe batao / tag karo!", W / 2, 960, F(int(62 * s_)), Y)
        if k > 1.8:
            ctext(d, "@salonqueueapp", W / 2, 1070, F(48, False), WH)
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
        for tt in [0.0, 1.5, 3.4, 4.6, 5.4, 7.2, 9.5, 12.0, 14.0, 16.0]:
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
