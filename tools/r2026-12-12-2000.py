"""2026-12-12 8 PM customer reel: 'Bas paanch minute, bhaiya!'
Hook: barber with scissors + big bubble 'Bas 5 minute!' + waiting guy on bench, stopwatch '5 MIN' ->
problem: stopwatch counts up 5..45 min, ghost bubbles 'Bas 5 minute!' pile up, guy slumps ->
yellow: 'Ab andaaza nahi' phone link -> Token #12 -> LIVE aage 4..1 (guy relaxed at home with chai) ->
chair 'Seedha kursi pe!' -> CTA logo + token link bio mein + salon list pe nahi? unhe tag karo.
Usage: python3 r2026-12-12-2000.py frames OUTDIR [timing.json] | python3 r2026-12-12-2000.py render out.mp4 [timing.json]
"""
import sys, json, math, subprocess, importlib.util, os
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__))
def _load(name, fn):
    s = importlib.util.spec_from_file_location(name, f'{HERE}/{fn}'); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
L = _load('lib', 'r2026-11-26-1600.py'); L2 = _load('lib2', 'r2026-11-28-2000.py'); L3 = _load('lib3', 'r2026-11-30-2000.py')
L4 = _load('lib4', 'r2026-12-02-2000.py'); L5 = _load('lib5', 'r2026-12-04-2000.py'); L8 = _load('lib8', 'r2026-12-08-2000.py')
W, H, FPS, Y, INK, WH, GREY, F = L.W, L.H, L.FPS, L.Y, L.INK, L.WH, L.GREY, L.F
pop, ctext, logo, phone, bubble, person, captions = L.pop, L.ctext, L.logo, L.phone, L.bubble, L.person, L.captions
stripes, yellow, chair, chai = L2.stripes, L2.yellow, L2.chair, L2.chai
cen, counter, browser = L3.cen, L3.counter, L3.browser
badge = L4.badge
salon_icon = L5.salon_icon
scissors = L8.scissors
RED = (226, 64, 64); GREEN = (40, 160, 80); WOOD = (120, 90, 60); DARK2 = (44, 49, 64)

LINES = [
    "Bas paanch minute,|bhaiya!",
    "Aur 45 minute baad bhi...|bench pe hi.",
    "Ab andaaza nahi...|token lo, ghar se hi.",
    "Phone pe live dikhega...|aage kitne log.",
    "Aage 1 bacha?|Tab niklo, seedha kursi pe!",
    "Token link bio mein.|Aapka salon list pe nahi?|Unhe tag karo!",
]
DEFAULT_T = [[0.0, 2.2], [2.2, 5.2], [5.2, 8.4], [8.4, 11.2], [11.2, 14.0], [14.0, 18.0]]

def groups(T):
    out = []
    for li, (line, (a, b)) in enumerate(zip(LINES, T)):
        gs = line.split('|'); tot = sum(len(g) + 3 for g in gs); t = a
        for g in gs:
            dt = (b - a) * (len(g) + 3) / tot; out.append((t, t + dt, g, li)); t += dt
    return out

def stopwatch(d, cx, cy, r, mins, col=RED):
    d.rounded_rectangle((cx - r * .18, cy - r * 1.32, cx + r * .18, cy - r * 1.05), int(r * .06), fill=col)
    d.rectangle((cx - r * .07, cy - r * 1.08, cx + r * .07, cy - r * .95), fill=col)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=WH, outline=col, width=int(r * .1))
    a = (mins % 60) / 60 * 2 * math.pi
    d.pieslice((cx - r * .8, cy - r * .8, cx + r * .8, cy + r * .8), -90, -90 + mins / 60 * 360, fill=(250, 215, 215))
    d.line([(cx, cy), (cx + math.sin(a) * r * .75, cy - math.cos(a) * r * .75)], fill=col, width=int(r * .07))
    d.ellipse((cx - r * .08, cy - r * .08, cx + r * .08, cy + r * .08), fill=INK)
    ctext(d, f"{int(mins)} MIN", cx, cy + r * .45, F(int(r * .34)), INK)

def barber(img, d, cx, cy, s, t):
    person(d, cx, cy, s, WH)
    d.rounded_rectangle((cx - 42 * s, cy - 10 * s, cx + 42 * s, cy + 42 * s), int(12 * s), fill=Y)  # apron
    scissors(img, cx + 80 * s, cy - 50 * s, 0.17 * s, 12 + 12 * abs(math.sin(t * 8)), WH)

def bench_guy(d, cx, y, s, slump=0.0, col=WH):
    d.rounded_rectangle((cx - 170 * s, y, cx + 170 * s, y + 24 * s), int(10 * s), fill=WOOD)
    for x in (cx - 140 * s, cx + 140 * s): d.rectangle((x - 9 * s, y + 24 * s, x + 9 * s, y + 90 * s), fill=WOOD)
    hx = cx + slump * 14 * s; hy = y - 120 * s + slump * 16 * s
    d.rounded_rectangle((cx - 42 * s, y - 80 * s, cx + 42 * s, y + 4 * s), int(22 * s), fill=col)
    d.ellipse((hx - 28 * s, hy - 28 * s, hx + 28 * s, hy + 28 * s), fill=col)

def home_guy(d, cx, cy, s):
    """relaxed at home on sofa"""
    d.rounded_rectangle((cx - 230 * s, cy - 40 * s, cx + 230 * s, cy + 130 * s), int(40 * s), fill=(90, 120, 190))
    d.rounded_rectangle((cx - 270 * s, cy - 110 * s, cx - 190 * s, cy + 130 * s), int(30 * s), fill=(70, 100, 170))
    d.rounded_rectangle((cx - 230 * s, cy - 170 * s, cx + 230 * s, cy - 30 * s), int(30 * s), fill=(70, 100, 170))
    person(d, cx - 40 * s, cy - 10 * s, 1.6 * s, WH)

def token_screen(k):
    def content(dd, Lr, pw, ph):
        cen(dd, "Aapka token", pw / 2, 200, F(48), GREY)
        sc = pop(k / 0.3); f = F(max(10, int(190 * sc)))
        b = dd.textbbox((0, 0), "#12", font=f); dd.text((pw / 2 - (b[2] + b[0]) / 2, 420 - (b[3] + b[1]) / 2), "#12", font=f, fill=INK)
        dd.rounded_rectangle((90, 580, pw - 90, 660), 40, fill=GREEN); cen(dd, "Confirmed", pw / 2, 590, F(44), WH)
        cen(dd, "No app download", pw / 2, 720, F(36, False), GREY)
    return content

GHOSTS = [(260, 560, 0.10), (800, 520, 0.25), (300, 820, 0.42), (790, 800, 0.58), (540, 680, 0.74)]

def frame(t, T, G):
    img = Image.new('RGBA', (W, H), INK + (255,)); d = ImageDraw.Draw(img)
    s1, s2, s3, s4, s5, s6 = [a for a, b in T]
    if t < s2:  # HOOK: barber promise
        stripes(d)
        ctext(d, '"BAS 5 MINUTE!"', W / 2, 240, F(104), Y, 6)
        stopwatch(d, 860, 760, 110, 5)
        bubble(img, "Bas 5 minute, bhaiya!", 470, 470, 0.9 + 0.1 * pop(t / 0.3), fs=56)
        barber(img, d, 330, 880, 2.6, t)
        bench_guy(d, 760, 1060, 1.3)
        d = ImageDraw.Draw(img)
    elif t < s3:  # PROBLEM: time keeps going
        stripes(d); k = t - s2; dur = s3 - s2; u = min(1, k / (dur * 0.8))
        mins = 5 + 40 * (u * u * (3 - 2 * u))
        ctext(d, "45 MINUTE BAAD...", W / 2, 240, F(92), Y, 6)
        for gx, gy, at in GHOSTS:
            if k > dur * at:
                bubble(img, "Bas 5 minute!", gx, gy, 0.7 * min(1, pop((k - dur * at) / 0.25)), dark=True, fs=48)
        stopwatch(d, W / 2, 680 + 0 * k, 150, mins)
        bench_guy(d, W / 2, 1110, 1.5, slump=min(1, k / dur))
        if k > dur * 0.55:
            badge(d, "Abhi bhi bench pe!", W / 2, 1300, pop((k - dur * 0.55) / 0.25) * 0.95 + 0.03 * math.sin(t * 12))
        d = ImageDraw.Draw(img)
    elif t < s6:  # SOLUTION on yellow
        d = yellow(img)
        logo(img, 'i', 170, 140, 250)
        if t < s4:
            k = t - s3; dur = s4 - s3
            ctext(d, "Ghar se hi!" if k > dur * 0.5 else "Ab andaaza nahi", W / 2 + 70, 250, F(68), INK)
            home_guy(d, 330, 1130, 0.95 * max(0.05, min(1, pop(k / 0.3))))
            if k < dur * 0.5:
                phone(img, 770, 760, 0.62 + 0.1 * pop(k / 0.3), browser(k, k > dur * 0.3))
            else:
                phone(img, 770, 760, 0.72, token_screen(k - dur * 0.5))
        elif t < s5:
            k = t - s4; dur = s5 - s4
            seg = dur / 4; n = max(1, 4 - int(k / seg))
            ctext(d, "LIVE: aage kitne log", W / 2 + 70, 250, F(62), INK)
            home_guy(d, 330, 1130, 0.95)
            d.ellipse((620, 1180, 900, 1235), fill=(225, 175, 10)); chai(d, 760, 1130)
            phone(img, 770, 720, 0.62, counter(n, k, seg, "Token #12"))
        else:
            k = t - s5; dur = s6 - s5
            ctext(d, "Seedha kursi pe!", W / 2 + 70, 250, F(68), INK)
            salon_icon(d, W / 2, 560, 0.95)
            chair(d, W / 2, 1000, 1.4 * max(0.05, min(1, pop(k / 0.3))))
            if k > 0.2: person(d, W / 2, 830, 1.7 * max(0.05, min(1, pop((k - 0.2) / 0.3))), WH)
            badge(d, "Andaaza nahi, live count!", W / 2, 1290, pop((k - 0.35) / 0.3) if k > 0.35 else 0, fill=GREEN, fs=56)
        d = ImageDraw.Draw(img)
    else:  # CTA
        k = t - s6
        stripes(d)
        logo(img, 'y', max(1, int(330 * pop(k / 0.4))), W / 2, 380)
        if k > 0.2:
            ps = pop((k - .2) / .35); bw, bh = 900 * ps, 180 * ps
            d.rounded_rectangle((W / 2 - bw / 2, 680 - bh / 2, W / 2 + bw / 2, 680 + bh / 2), int(60 * ps) + 1, fill=Y)
            ctext(d, "Token link bio mein", W / 2, 680, F(max(10, int(72 * ps))), INK)
        if k > 1.0:
            s_ = min(1, pop((k - 1.0) / .3))
            ctext(d, "Aapka salon list pe nahi?", W / 2, 880, F(max(10, int(58 * s_))), WH)
            ctext(d, "Unhe batao / tag karo!", W / 2, 960, F(max(10, int(62 * s_))), Y)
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
        for tt in [0.0, 1.5, 3.0, 4.8, 5.6, 7.5, 10.0, 12.8, 15.0, 17.5]:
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
