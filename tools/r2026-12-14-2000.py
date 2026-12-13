"""2026-12-14 8 PM owner reel: 'Salon owner ho? Teen sawaal... pandrah second mein jawab!'
FAQ flashcards + countdown stopwatch. Hook: 3 fanned question cards + 15s stopwatch in frame 1 ->
problem: bench + bubble flood -> Q1 app chahiye? NAHI stamp + scan/token phone -> Q2 kaise pata? live counter ->
Q3 chhota shehar? KOI BAAT NAHI stamp + skyline row with pins -> CTA logo + DM karo JOIN + kisi bhi shehar se.
Usage: python3 r2026-12-14-2000.py frames OUTDIR [timing.json] | python3 r2026-12-14-2000.py render out.mp4 [timing.json]
"""
import sys, json, math, subprocess, importlib.util, os
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__))
def _load(name, fn):
    s = importlib.util.spec_from_file_location(name, f'{HERE}/{fn}'); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
L = _load('lib', 'r2026-11-26-1600.py'); L2 = _load('lib2', 'r2026-11-28-2000.py'); L3 = _load('lib3', 'r2026-11-30-2000.py')
L4 = _load('lib4', 'r2026-12-02-2000.py'); L7 = _load('lib7', 'r2026-12-03-2000.py'); L11 = _load('lib11', 'r2026-12-11-2000.py')
W, H, FPS, Y, INK, WH, GREY, F = L.W, L.H, L.FPS, L.Y, L.INK, L.WH, L.GREY, L.F
pop, ctext, logo, phone, bubble, person, captions, clock = L.pop, L.ctext, L.logo, L.phone, L.bubble, L.person, L.captions, L.clock
stripes, yellow = L2.stripes, L2.yellow
cen, counter = L3.cen, L3.counter
badge = L4.badge
wall_poster = L7.wall_poster
scan_screen, check = L11.scan_screen, L11.check
RED = (226, 64, 64); GREEN = (40, 160, 80); DARK2 = (44, 49, 64)

LINES = [
    "Salon owner ho?|Teen sawaal...|pandrah second mein jawab!",
    "Din bhar|ek hi sawaal sunte ho:|kitne log aage hain?",
    "Pehla: customer ko|app chahiye? Nahi!|Bas QR scan,|token mil gaya.",
    "Doosra: use kaise|pata chalega?|Phone pe live...|aage kitne log.",
    "Teesra: chhota shehar?|Koi baat nahi...|kisi bhi shehar se|join karo.",
    "Bas DM karo JOIN...|aur bench ko aaram do!",
]
DEFAULT_T = [[0.0, 2.6], [2.6, 5.4], [5.4, 8.9], [8.9, 12.0], [12.0, 15.4], [15.4, 18.2]]

def groups(T):
    out = []
    for li, (line, (a, b)) in enumerate(zip(LINES, T)):
        gs = line.split('|'); tot = sum(len(g) + 3 for g in gs); t = a
        for g in gs:
            dt = (b - a) * (len(g) + 3) / tot; out.append((t, t + dt, g, li)); t += dt
    return out

def stopwatch(d, cx, cy, r, secs, frac, col=INK, face=WH):
    """frac = remaining fraction 0..1"""
    d.rectangle((cx - 18, cy - r - 40, cx + 18, cy - r - 8), fill=col)
    d.rounded_rectangle((cx - 40, cy - r - 58, cx + 40, cy - r - 34), 10, fill=col)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=face, outline=col, width=12)
    if frac > 0.001:
        d.pieslice((cx - r + 18, cy - r + 18, cx + r - 18, cy + r - 18), -90, -90 + 360 * frac, fill=RED if secs <= 5 else Y)
    d.ellipse((cx - r * .55, cy - r * .55, cx + r * .55, cy + r * .55), fill=face)
    ctext(d, f"{secs}", cx, cy - 4, F(int(r * .62)), col)

def card(img, cx, cy, s, ang, head, body, headcol=INK, bfs=64):
    if s < 0.05: return
    cw, ch = 760, 330
    lay = Image.new('RGBA', (cw + 40, ch + 40), (0, 0, 0, 0)); dd = ImageDraw.Draw(lay)
    dd.rounded_rectangle((24, 28, cw + 24, ch + 28), 40, fill=(0, 0, 0, 90))
    dd.rounded_rectangle((10, 10, cw + 10, ch + 10), 40, fill=WH, outline=INK, width=8)
    dd.rounded_rectangle((10, 10, cw + 10, 110), 40, fill=headcol); dd.rectangle((10, 70, cw + 10, 110), fill=headcol)
    cen(dd, head, cw / 2 + 10, 28, F(52), Y if headcol == INK else WH)
    lines = body.split('\n'); lh = bfs * 1.25; y0 = 120 + (ch - 110 - lh * len(lines)) / 2
    for i, ln in enumerate(lines):
        cen(dd, ln, cw / 2 + 10, y0 + lh * i, F(bfs), INK)
    lay = lay.rotate(ang, resample=Image.BICUBIC, expand=True)
    lay = lay.resize((max(1, int(lay.width * s)), max(1, int(lay.height * s))), Image.LANCZOS)
    img.alpha_composite(lay, (int(cx - lay.width / 2), int(cy - lay.height / 2)))

def stamp(img, txt, cx, cy, s, ang=-10, col=RED, fs=120):
    if s < 0.05: return
    tmp = ImageDraw.Draw(Image.new('RGBA', (1, 1))); f = F(fs)
    tw = tmp.textlength(txt, font=f); bw, bh = int(tw + 90), int(fs * 1.55)
    lay = Image.new('RGBA', (bw + 20, bh + 20), (0, 0, 0, 0)); dd = ImageDraw.Draw(lay)
    dd.rounded_rectangle((10, 10, bw + 10, bh + 10), 30, fill=WH, outline=col, width=14)
    dd.text((bw / 2 + 10, bh / 2 + 10), txt, font=f, fill=col, anchor='mm')
    lay = lay.rotate(ang, resample=Image.BICUBIC, expand=True)
    sc = s * (1 + 0.6 * max(0, 1 - s))  # slam in from bigger
    lay = lay.resize((max(1, int(lay.width * sc)), max(1, int(lay.height * sc))), Image.LANCZOS)
    img.alpha_composite(lay, (int(cx - lay.width / 2), int(cy - lay.height / 2)))

def building(d, x, base, w, h, col, win=(255, 236, 160)):
    d.rectangle((x, base - h, x + w, base), fill=col)
    for yy in range(int(base - h + 25), int(base - 30), 55):
        for xx in range(int(x + 18), int(x + w - 30), 48):
            d.rectangle((xx, yy, xx + 22, yy + 28), fill=win)

def pin(d, cx, cy, s, col=RED):
    if s < 0.05: return
    r = 38 * s
    d.ellipse((cx - r, cy - r * 2.2, cx + r, cy - r * .2), fill=col, outline=WH, width=5)
    d.polygon([(cx - r * .75, cy - r * .8), (cx + r * .75, cy - r * .8), (cx, cy + r * .4)], fill=col)
    d.ellipse((cx - r * .38, cy - r * 1.58, cx + r * .38, cy - r * .82), fill=WH)

def sw_secs(t, T):
    """stopwatch counts 15 -> 0 across problem..CTA start"""
    a, b = T[1][0], T[5][0]
    u = max(0, min(1, (t - a) / (b - a)))
    return max(0, math.ceil(15 * (1 - u) - 1e-6)), 1 - u

def frame(t, T, G):
    img = Image.new('RGBA', (W, H), INK + (255,)); d = ImageDraw.Draw(img)
    s1, s2, s3, s4, s5, s6 = [a for a, b in T]
    secs, frac = sw_secs(t, T)
    if t < s2:  # HOOK: fanned cards + stopwatch, already in frame 1
        d = yellow(img)
        badge(d, "SALON OWNER HO?", W / 2, 230, 1.0 + 0.03 * math.sin(t * 9), fill=INK, fg=Y, fs=72)
        ctext(d, "3 SAWAAL", W / 2, 390, F(150), INK)
        k = t - s1
        for i, (cx, cy, ang) in [(0, (300, 840, 10)), (2, (780, 840, -10)), (1, (540, 760, 0))]:
            sc = 0.62 * (0.92 + 0.08 * min(1, pop(k / 0.25)))
            card(img, cx, cy + 10 * math.sin(t * 4 + i), sc, ang, f"Q{i + 1}", "?", headcol=INK if i != 1 else RED, bfs=170)
        stopwatch(d, W / 2, 1165, 125, 15, 1.0)
        ctext(d, "jawab 15 sec mein!", W / 2, 1340, F(62), INK)
    elif t < s3:  # PROBLEM: dark, bench + bubble flood + stopwatch starts
        stripes(d); k = t - s2; dur = s3 - s2
        badge(d, "DIN BHAR...", W / 2, 230, 1.0, fill=RED)
        L4.bench(d, 7, y=1180)
        for txt, x, y, at in L11.BUBS:
            at2 = at * dur / 1.8
            if k > at2:
                bubble(img, txt, x, y, pop((k - at2) / 0.25) * 0.82 + 0.02 * math.sin(t * 9 + x), fs=48)
        stopwatch(d, 930, 300, 85, secs, frac, col=WH, face=INK)
    elif t < s6:  # Q1..Q3 on yellow
        d = yellow(img)
        logo(img, 'i', 170, 140, 250)
        stopwatch(d, 940, 270, 85, secs, frac)
        if t < s4:
            k = t - s3; dur = s4 - s3
            card(img, W / 2, 560, min(1, pop(k / 0.3)), -2, "Q1", "Customer ko\napp chahiye?")
            phone(img, 740, 1080, 0.55, scan_screen(max(0, k - dur * 0.45)))
            wall_poster(d, 270, 1060, 0.66)
            if k > dur * 0.25:
                stamp(img, "NAHI!", 330, 760, min(1, pop((k - dur * 0.25) / 0.22)), ang=-12)
        elif t < s5:
            k = t - s4; dur = s5 - s4
            card(img, W / 2, 560, min(1, pop(k / 0.3)), 2, "Q2", "Customer ko\nkaise pata chalega?")
            seg = dur / 4; n = max(1, 4 - int(k / seg))
            phone(img, W / 2 + 200, 1080, 0.55, counter(n, k, seg, "Token #9"))
            if k > 0.5:
                badge(d, "LIVE", 250, 960, min(1, pop((k - .5) / .25)) * (1 + 0.05 * math.sin(t * 12)), fill=RED, fs=80)
                ctext(d, "aage", 250, 1080, F(60), INK); ctext(d, "kitne log", 250, 1150, F(60), INK)
        else:
            k = t - s5; dur = s6 - s5
            card(img, W / 2, 560, min(1, pop(k / 0.3)), -2, "Q3", "Mera shehar\nchhota hai?")
            base = 1330
            blds = [(70, 150, 260), (240, 120, 380), (380, 170, 220), (570, 130, 330), (720, 160, 250), (900, 120, 300)]
            for i, (x, w, h) in enumerate(blds):
                gs = min(1, pop((k - 0.15 * i) / 0.3)) if k > 0.15 * i else 0
                if gs > 0.02: building(d, x, base, w, h * gs, INK)
            d.rectangle((0, base, W, base + 14), fill=INK)
            for i, (x, w, h) in enumerate(blds):
                at = 0.6 + 0.18 * i
                if k > at: pin(d, x + w / 2, base - h - 20, min(1, pop((k - at) / 0.25)), col=RED if i % 2 == 0 else GREEN)
            if k > dur * 0.3:
                stamp(img, "KOI BAAT NAHI!", W / 2, 830, min(1, pop((k - dur * 0.3) / 0.22)), ang=-6, col=GREEN, fs=96)
    else:  # CTA
        k = t - s6
        stripes(d)
        logo(img, 'y', max(1, int(340 * pop(k / 0.4))), W / 2, 380)
        if k > 0.2:
            ctext(d, "Salon owner ho?", W / 2, 630, F(int(70 * min(1, pop((k - .2) / .3)))), WH)
        if k > 0.5:
            ps = pop((k - .5) / .35); bw, bh = 820 * ps, 190 * ps
            d.rounded_rectangle((W / 2 - bw / 2, 800 - bh / 2, W / 2 + bw / 2, 800 + bh / 2), int(60 * ps) + 1, fill=Y)
            ctext(d, 'DM karo "JOIN"', W / 2, 800, F(max(10, int(84 * ps))), INK)
        if k > 1.2:
            s_ = min(1, pop((k - 1.2) / .3))
            ctext(d, "Kisi bhi shehar se", W / 2, 985, F(int(66 * s_)), Y)
            ctext(d, "@salonqueueapp", W / 2, 1100, F(50, False), WH)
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
        for tt in [0.0, 1.5, 4.0, 6.0, 7.8, 10.5, 12.5, 14.6, 16.0, 18.5]:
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
