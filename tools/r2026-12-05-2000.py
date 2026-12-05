"""2026-12-05 8 PM owner reel: 'Kal Sunday hai, bhai... bench full hone wala hai!'
Saturday-night RUSH METER swinging into red in frame 1 -> bench filling up + flood of 'kitne log aage?' bubbles
-> QR poster on salon wall -> customer token from home + LIVE aage 3/2 -> rush meter back to green, calm bench
-> logo + DM JOIN, aaj raat, kisi bhi shehar se.
Reuses helpers from r2026-11-26-1600.py, r2026-11-28-2000.py, r2026-11-30-2000.py, r2026-12-01-2000.py,
r2026-12-02-2000.py, r2026-12-03-2000.py.
Usage: python3 r2026-12-05-2000.py frames OUTDIR [timing.json] | python3 r2026-12-05-2000.py render out.mp4 [timing.json]
"""
import sys, json, math, subprocess, importlib.util, os
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__))
def _load(name, fn):
    s = importlib.util.spec_from_file_location(name, f'{HERE}/{fn}'); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
L = _load('lib', 'r2026-11-26-1600.py'); L2 = _load('lib2', 'r2026-11-28-2000.py'); L3 = _load('lib3', 'r2026-11-30-2000.py')
L4 = _load('lib4', 'r2026-12-01-2000.py'); L5 = _load('lib5', 'r2026-12-02-2000.py'); L6 = _load('lib6', 'r2026-12-03-2000.py')
W, H, FPS, Y, INK, WH, GREY, F = L.W, L.H, L.FPS, L.Y, L.INK, L.WH, L.GREY, L.F
pop, ctext, logo, phone, bubble, person, captions = L.pop, L.ctext, L.logo, L.phone, L.bubble, L.person, L.captions
stripes, yellow = L2.stripes, L2.yellow
cen, counter = L3.cen, L3.counter
house, badge, bench = L4.house, L5.badge, L5.bench
wall_poster, token_screen = L6.wall_poster, L6._token
RED = (226, 64, 64); GREEN = (40, 160, 80); LG = (225, 228, 235)

LINES = [
    "Kal Sunday hai, bhai...|bench full|hone wala hai!",
    "Aur din bhar|wahi sawaal...|kitne log aage hain?",
    "Simple tareeka:|wall pe ek QR lagao.",
    "Customer ghar se|token le, phone pe live|dekhe aage kitne log.",
    "Baari paas aaye,|tab aaye.|Bench bhi shaant!",
    "Salon owner?|Aaj hi DM karo JOIN...|kisi bhi shehar se!",
]
DEFAULT_T = [[0.0, 2.6], [2.6, 5.4], [5.4, 7.6], [7.6, 11.0], [11.0, 13.6], [13.6, 17.0]]

def groups(T):
    out = []
    for li, (line, (a, b)) in enumerate(zip(LINES, T)):
        gs = line.split('|'); tot = sum(len(g) + 3 for g in gs); t = a
        for g in gs:
            dt = (b - a) * (len(g) + 3) / tot; out.append((t, t + dt, g, li)); t += dt
    return out

def meter(d, cx, cy, r, v, label=True, dark=True):
    """half-circle rush gauge, v in 0..1 (green -> yellow -> red)"""
    segs = [((40, 160, 80), 180, 240), ((249, 200, 14), 240, 300), ((226, 64, 64), 300, 360)]
    if not dark:
        rr = r + 10; d.arc((cx - rr, cy - rr, cx + rr, cy + rr), 180, 360, fill=INK, width=int(r * 0.22) + 20)
    for col, a0, a1 in segs:
        d.arc((cx - r, cy - r, cx + r, cy + r), a0, a1, fill=col, width=int(r * 0.22))
    if label:
        fg = WH if dark else INK
        for txt, a in (("Chill", 200), ("Busy", 270), ("RUSH", 340)):
            ra = math.radians(a); rr = r * 0.62
            ctext(d, txt, cx + rr * math.cos(ra), cy + rr * math.sin(ra) + 10, F(int(r * 0.13)), fg)
    a = math.radians(180 + 180 * max(0, min(1, v)))
    tip = (cx + r * 0.86 * math.cos(a), cy + r * 0.86 * math.sin(a))
    nx, ny = -math.sin(a) * r * 0.05, math.cos(a) * r * 0.05
    d.polygon([(cx + nx, cy + ny), (cx - nx, cy - ny), tip], fill=WH if dark else INK)
    d.ellipse((cx - r * 0.08, cy - r * 0.08, cx + r * 0.08, cy + r * 0.08), fill=Y)

def moon(d, cx, cy, r, bg):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(245, 240, 220))
    d.ellipse((cx - r + r * 0.55, cy - r - r * 0.2, cx + r + r * 0.55, cy + r - r * 0.2), fill=bg)

def frame(t, T, G):
    img = Image.new('RGBA', (W, H), INK + (255,)); d = ImageDraw.Draw(img)
    s1, s2, s3, s4, s5, s6 = [a for a, b in T]
    if t < s2:  # HOOK: rush meter already on screen at frame 1, swinging into red
        stripes(d)
        moon(d, 190, 560, 55, INK)
        ctext(d, "KAL SUNDAY", W / 2, 260, F(120), Y, 6)
        v = 0.45 + 0.5 * min(1, t / 1.2) + (0.03 * math.sin(t * 40) if t > 1.2 else 0)
        meter(d, W / 2, 900, 380, v)
        ctext(d, "RUSH METER", W / 2, 990, F(54), WH)
        badge(d, "Bench FULL hone wala!", W / 2, 1180, pop((t - 0.8) / 0.3) if t > 0.8 else 0, fill=RED, fs=60)
    elif t < s3:  # PROBLEM: bench fills + flood of questions
        stripes(d); k = t - s2; dur = s3 - s2
        ctext(d, "DIN BHAR WAHI SAWAAL", W / 2, 240, F(80), RED, 6, WH)
        n = min(7, 3 + int(k / dur * 6))
        bench(d, n, y=1120)
        qs = [("Kitne log aage hain?", 330, 470), ("Kitna time?", 760, 620), ("Abhi aa jaun?", 300, 780),
              ("Mera number kab?", 720, 930), ("Bhaiya, kitne log?", 380, 1340)]
        for i, (q, x, y) in enumerate(qs):
            st = i * dur * 0.16
            if k > st:
                bubble(img, q, x, y, 0.92 * min(1, pop((k - st) / 0.25)), dark=(i % 2 == 1), fs=50)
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
        else:  # calm: meter back to green, short bench
            k = t - s5
            ctext(d, "Bench bhi shaant!", W / 2 + 70, 250, F(66), INK)
            v = 0.95 - 0.8 * min(1, k / 0.9)
            meter(d, W / 2, 760, 340, v, dark=False)
            ctext(d, "RUSH METER", W / 2, 840, F(50), INK)
            bench(d, 2, y=1250, cols=[INK, INK])
            badge(d, "Baari paas aaye, tab aaye", W / 2, 970, pop((k - 0.6) / 0.3) if k > 0.6 else 0, fill=GREEN, fs=54)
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
        for tt in [0.0, 1.5, S[1] + 0.3, S[1] + 2.4, S[2] + 1.2, S[3] + 0.8, S[3] + 2.6, S[4] + 1.5, S[5] + 0.1, S[5] + 2.5]:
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
