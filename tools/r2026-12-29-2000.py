"""2026-12-29 run (for Wed 30 Dec 8 PM) owner reel: 'Salon owner ho? Kal 31st... saal ka sabse bada rush!'
Hook: tear-off CALENDAR '31 DEC' slams in + queue of people marching in + 'SAAL KA SABSE BADA RUSH' -> problem: bench full + bubbles, red slash ->
yellow: wall QR + customer token -> LIVE aage 4..1 + No app download -> calendar page flips to '1 JAN' + fireworks + bench khaali ->
CTA logo + Salon owner ho? + DM karo JOIN + kisi bhi shehar se.
Usage: python3 r2026-12-29-2000.py frames OUTDIR [timing.json] | python3 r2026-12-25-2000.py render out.mp4 [timing.json]
"""
import sys, json, math, subprocess, importlib.util, os
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__))
def _load(name, fn):
    s = importlib.util.spec_from_file_location(name, f'{HERE}/{fn}'); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
L = _load('lib', 'r2026-11-26-1600.py'); L2 = _load('lib2', 'r2026-11-28-2000.py'); L3 = _load('lib3', 'r2026-11-30-2000.py')
L4 = _load('lib4', 'r2026-12-02-2000.py'); L7 = _load('lib7', 'r2026-12-03-2000.py'); L16 = _load('lib16', 'r2026-12-16-2000.py')
W, H, FPS, Y, INK, WH, GREY, F = L.W, L.H, L.FPS, L.Y, L.INK, L.WH, L.GREY, L.F
pop, ctext, logo, phone, bubble, person, captions = L.pop, L.ctext, L.logo, L.phone, L.bubble, L.person, L.captions
stripes, yellow, chair = L2.stripes, L2.yellow, L2.chair
counter, browser = L3.counter, L3.browser
badge, bench = L4.badge, L4.bench
scissors, wall_poster = L7.scissors, L7.wall_poster
RED = (226, 64, 64); GREEN = (40, 160, 80); ORANGE = (245, 140, 20); MARI = (250, 180, 20)

LINES = [
    "Salon owner ho?|Kal 31st...|saal ka sabse bada rush!",
    "Bench full...|aur sabka ek sawaal:|'kitne log aage?'",
    "Wall pe ek QR lagao...|customer khud token le.",
    "No app download...|phone pe live:|aage kitne log.",
    "Naya saal...|bench khaali,|focus sirf haircut pe.",
    "Kisi bhi shehar se...|DM karo JOIN!",
]
DEFAULT_T = [[0.0, 3.3], [3.3, 6.1], [6.1, 9.1], [9.1, 12.1], [12.1, 15.0], [15.0, 18.0]]

def gauge(d, cx, cy, r, v, label=True):
    """semicircle rush meter, v in 0..1 (0 = CHILL, 1 = MAX)"""
    segs = [(GREEN, 180, 240), (MARI, 240, 300), (RED, 300, 360)]
    for col, a0, a1 in segs:
        d.arc((cx - r, cy - r, cx + r, cy + r), a0, a1, fill=col, width=int(r * 0.22))
    ang = math.radians(180 + 180 * max(0, min(1, v)))
    d.line([(cx, cy), (cx + math.cos(ang) * r * 0.82, cy + math.sin(ang) * r * 0.82)], fill=WH, width=int(r * 0.07))
    d.ellipse((cx - r * 0.1, cy - r * 0.1, cx + r * 0.1, cy + r * 0.1), fill=WH)
    if label:
        ctext(d, "CHILL", cx - r * 0.78, cy + r * 0.2, F(max(8, int(r * 0.15))), GREEN)
        ctext(d, "MAX", cx + r * 0.8, cy + r * 0.2, F(max(8, int(r * 0.15))), RED)

def fireworks(d, t, cx, cy, r, col, t0):
    k = t - t0
    if k <= 0 or k > 1.4: return
    rr = r * min(1, k / 0.5); a = max(0, 1 - max(0, k - 0.6) / 0.8)
    if a <= 0: return
    for i in range(12):
        ang = i * math.pi / 6
        x1, y1 = cx + math.cos(ang) * rr * 0.45, cy + math.sin(ang) * rr * 0.45
        x2, y2 = cx + math.cos(ang) * rr, cy + math.sin(ang) * rr
        d.line([(x1, y1), (x2, y2)], fill=col, width=8)
        d.ellipse((x2 - 9, y2 - 9, x2 + 9, y2 + 9), fill=col)

def groups(T):
    out = []
    for li, (line, (a, b)) in enumerate(zip(LINES, T)):
        gs = line.split('|'); tot = sum(len(g) + 3 for g in gs); t = a
        for g in gs:
            dt = (b - a) * (len(g) + 3) / tot; out.append((t, t + dt, g, li)); t += dt
    return out

def clicker(d, cx, cy, s, n, col=WH, numcol=INK):
    """hand tally counter: round body, window with number, top button, finger ring"""
    d.ellipse((cx - 190 * s, cy - 190 * s, cx + 190 * s, cy + 190 * s), fill=col, outline=Y, width=max(1, int(14 * s)))
    d.rounded_rectangle((cx - 40 * s, cy - 250 * s, cx + 40 * s, cy - 185 * s), int(14 * s), fill=GREY)
    d.ellipse((cx - 70 * s, cy + 170 * s, cx + 70 * s, cy + 300 * s), outline=col, width=max(1, int(22 * s)))
    d.rounded_rectangle((cx - 140 * s, cy - 75 * s, cx + 140 * s, cy + 75 * s), int(18 * s), fill=INK)
    ctext(d, f"{n:03d}", cx, cy, F(max(8, int(110 * s))), numcol if numcol != INK else Y)

def toran(d, t, y=150):
    d.line([(0, y), (W, y)], fill=(60, 140, 60), width=8)
    for i in range(14):
        x = 40 + i * 78; drop = 60 + 40 * (i % 2)
        for j in range(4):
            yy = y + 20 + j * (drop / 3) + 3 * math.sin(t * 3 + i)
            d.ellipse((x - 20, yy - 20, x + 20, yy + 20), fill=ORANGE if (i + j) % 2 else MARI)


def calendar(d, cx, cy, s, day, mon, top=RED, flip=0.0):
    """tear-off calendar page; flip 0..1 lifts the page away (drawn as shrinking height from top)"""
    w, h = 520 * s, 560 * s
    d.rounded_rectangle((cx - w/2, cy - h/2, cx + w/2, cy + h/2), int(40*s)+1, fill=WH)
    d.rounded_rectangle((cx - w/2, cy - h/2, cx + w/2, cy - h/2 + 150*s), int(40*s)+1, fill=top)
    d.rectangle((cx - w/2, cy - h/2 + 100*s, cx + w/2, cy - h/2 + 150*s), fill=top)
    for i in (-1, 1):
        d.rounded_rectangle((cx + i*130*s - 18*s, cy - h/2 - 40*s, cx + i*130*s + 18*s, cy - h/2 + 40*s), int(12*s)+1, fill=GREY)
    ctext(d, mon, cx, cy - h/2 + 78*s, F(max(8, int(78*s))), WH)
    ctext(d, day, cx, cy + 70*s, F(max(8, int(260*s))), INK)

def queue(d, t, y, n=7, col=WH, t0=0.0):
    for i in range(n):
        x = W + 120 - (t - t0) * 900 + i * 140
        x = max(110 + i * 140, x)
        person(d, x, y, 1.1, col)

def frame(t, T, G):
    img = Image.new('RGBA', (W, H), INK + (255,)); d = ImageDraw.Draw(img)
    s1, s2, s3, s4, s5, s6 = [a for a, b in T]
    if t < s2:  # HOOK: calendar 31 DEC + queue marching in
        stripes(d)
        ps = min(1, pop(t / 0.35)) if t > 0 else 0.05
        calendar(d, W / 2, 640, max(0.05, 0.95 * ps + 0.05 * (1 - ps)) * (1 + 0.03 * math.sin(t * 30) * (t > 0.4)), "31", "DEC")
        ctext(d, "KAL 31st!", W / 2, 230, F(100), Y, 6)
        queue(d, t, 1250, 7, WH, 0.25)
        if t > 1.3:
            ps2 = min(1, pop((t - 1.3) / 0.3)); bw, bh = 900 * ps2, 150 * ps2
            d.rounded_rectangle((W/2 - bw/2, 1000 - bh/2, W/2 + bw/2, 1000 + bh/2), int(50*ps2)+1, fill=RED)
            ctext(d, "SABSE BADA RUSH!", W/2, 1000, F(max(10, int(76*ps2))), WH)
    elif t < s3:  # PROBLEM: bench full + same question
        stripes(d); k = t - s2; dur = s3 - s2
        ctext(d, "BENCH FULL", W / 2, 300, F(110), WH, 6)
        bench(d, 7, y=1080, cols=[WH, (200, 205, 215)] * 4)
        for i in range(4):
            if k > i * dur / 6:
                bubble(img, "kitna time?" if i % 2 == 0 else "kitne log aage?", 300 + (i % 2) * 450, 560 + (i // 2) * 160,
                       0.8 * min(1, pop((k - i * dur / 6) / 0.22)), dark=i % 2 == 0, fs=48)
        d = ImageDraw.Draw(img)
        if k > dur * 0.72:
            c = min(1, (k - dur * 0.72) / 0.25)
            d.line([(170, 230), (170 + 740 * c, 230 + 260 * c)], fill=RED, width=22)
    elif t < s6:  # SOLUTION on yellow
        d = yellow(img)
        logo(img, 'i', 170, 140, 250)
        if t < s4:
            k = t - s3; dur = s4 - s3
            ctext(d, "Wall pe ek QR" if k < dur * 0.5 else "Khud token!", W / 2 + 70, 250, F(70), INK)
            wall_poster(d, 330, 820, 0.85 * max(0.05, min(1, pop(k / 0.3))))
            if k < dur * 0.5:
                phone(img, 800, 820, 0.55 + 0.08 * pop(k / 0.3), browser(k, k > dur * 0.3))
            else:
                phone(img, 800, 820, 0.62, L16.token_screen(k - dur * 0.5))
            d = ImageDraw.Draw(img)
            person(d, 800, 1360, 1.5, INK)
        elif t < s5:
            k = t - s4; dur = s5 - s4
            seg = dur / 4; n = max(1, 4 - int(k / seg))
            ctext(d, "LIVE: aage kitne log", W / 2 + 70, 250, F(62), INK)
            phone(img, W / 2, 760, 0.66, counter(n, k, seg, "Token #21"))
            d = ImageDraw.Draw(img)
            badge(d, "No app download", W / 2, 1330, min(1, pop(k / 0.3)), fill=GREEN, fs=60)
        else:
            k = t - s5; dur = s6 - s5
            ctext(d, "Naya saal!", W / 2 + 70, 250, F(76), INK)
            d.rounded_rectangle((W/2 - 330, 380, W/2 + 330, 860), 40, fill=INK)
            if k < 0.45:
                calendar(d, W / 2, 640, 0.7 * (1 - 0.5 * k / 0.45) + 0.0001, "31", "DEC")
            else:
                calendar(d, W / 2, 640, 0.7 * min(1, pop((k - 0.45) / 0.3)) + 0.0001, "1", "JAN", top=GREEN)
            fireworks(d, t, W / 2 - 230, 470, 130, Y, s5 + 0.6)
            fireworks(d, t, W / 2 + 230, 520, 110, MARI, s5 + 0.9)
            bench(d, 2, y=1130, cols=[INK, INK])
            badge(d, "Bench khaali, focus haircut", W / 2, 1310, pop((k - 0.35) / 0.3) if k > 0.35 else 0, fill=GREEN, fs=54)
        d = ImageDraw.Draw(img)
    else:  # CTA
        k = t - s6
        stripes(d)
        logo(img, 'y', max(1, int(330 * pop(k / 0.4))), W / 2, 380)
        if k > 0.15:
            ctext(d, "Salon owner ho?", W / 2, 640, F(max(10, int(64 * min(1, pop((k - .15) / .3))))), WH)
        if k > 0.35:
            ps = pop((k - .35) / .35); bw, bh = 860 * ps, 190 * ps
            d.rounded_rectangle((W / 2 - bw / 2, 800 - bh / 2, W / 2 + bw / 2, 800 + bh / 2), int(60 * ps) + 1, fill=Y)
            ctext(d, 'DM karo "JOIN"', W / 2, 800, F(max(10, int(82 * ps))), INK)
        if k > 0.9:
            s_ = min(1, pop((k - 0.9) / .3))
            ctext(d, "Kisi bhi shehar se", W / 2, 970, F(max(10, int(62 * s_))), Y)
        if k > 1.5:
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
        for tt in [0.05, 0.6, 2.0, 4.5, 6.5, 8.3, 10.5, 12.3, 13.6, 15.6, 18.5]:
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
