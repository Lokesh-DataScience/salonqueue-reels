"""2026-12-19 reel (drafted for Sun 20 Dec 8 PM), customer: 'Salon pahunche, bench full? Ghar wapas jao!'
Hook: full bench + red BENCH FULL stamp + guy at door with arrow back home ->
problem: clock spinning over slumped bench, '1 GHANTA?' ->
yellow demo: wall QR + phone scan -> token (no app) -> home with chai, LIVE aage 4..1 -> chair 'seedha kursi pe' ->
CTA logo + token link bio mein + apne salon ko batao.
Usage: python3 r2026-12-19-2000.py frames OUTDIR [timing.json] | python3 r2026-12-19-2000.py render out.mp4 [timing.json]
"""
import sys, json, math, subprocess, importlib.util, os
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__))
def _load(name, fn):
    s = importlib.util.spec_from_file_location(name, f'{HERE}/{fn}'); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
L = _load('lib', 'r2026-11-26-1600.py'); L2 = _load('lib2', 'r2026-11-28-2000.py'); L3 = _load('lib3', 'r2026-11-30-2000.py')
L4 = _load('lib4', 'r2026-12-02-2000.py'); L7 = _load('lib7', 'r2026-12-03-2000.py'); L12 = _load('lib12', 'r2026-12-12-2000.py')
L16 = _load('lib16', 'r2026-12-16-2000.py')
W, H, FPS, Y, INK, WH, GREY, F = L.W, L.H, L.FPS, L.Y, L.INK, L.WH, L.GREY, L.F
pop, ctext, logo, phone, person, captions, clock = L.pop, L.ctext, L.logo, L.phone, L.person, L.captions, L.clock
stripes, yellow, chair, chai = L2.stripes, L2.yellow, L2.chair, L2.chai
counter, browser, stamp = L3.counter, L3.browser, L3.stamp
badge, bench = L4.badge, L4.bench
wall_poster = L7.wall_poster
bench_guy, home_guy = L12.bench_guy, L12.home_guy
RED = (226, 64, 64); GREEN = (40, 160, 80)

LINES = [
    "Salon pahunche...|bench full?|Ghar wapas jao!",
    "Ek ghanta yahan baithna?|Na baba!",
    "Wall pe QR scan karo...|token mil gaya.|No app download.",
    "Ghar jao, chai piyo...|phone pe live dekho,|aage kitne log.",
    "Aage ek bacha?|Tab aao... seedha kursi pe!",
    "Token link bio mein...|apne salon ko bhi batao!",
]
DEFAULT_T = [[0.0, 2.8], [2.8, 5.2], [5.2, 8.4], [8.4, 11.6], [11.6, 14.2], [14.2, 17.2]]

def groups(T):
    out = []
    for li, (line, (a, b)) in enumerate(zip(LINES, T)):
        gs = line.split('|'); tot = sum(len(g) + 3 for g in gs); t = a
        for g in gs:
            dt = (b - a) * (len(g) + 3) / tot; out.append((t, t + dt, g, li)); t += dt
    return out

def house(d, cx, cy, s, col=WH):
    d.polygon([(cx - 120 * s, cy - 20 * s), (cx, cy - 130 * s), (cx + 120 * s, cy - 20 * s)], fill=Y)
    d.rectangle((cx - 95 * s, cy - 20 * s, cx + 95 * s, cy + 110 * s), fill=col)
    d.rectangle((cx - 25 * s, cy + 30 * s, cx + 25 * s, cy + 110 * s), fill=INK)

def arrow(d, x0, x1, y, col=Y, w=18):
    d.line([(x0, y), (x1, y)], fill=col, width=w)
    sgn = 1 if x1 > x0 else -1
    d.polygon([(x1 + sgn * 40, y), (x1 - sgn * 10, y - 38), (x1 - sgn * 10, y + 38)], fill=col)

def frame(t, T, G):
    img = Image.new('RGBA', (W, H), INK + (255,)); d = ImageDraw.Draw(img)
    s1, s2, s3, s4, s5, s6 = [a for a, b in T]
    if t < s2:  # HOOK: bench full -> go home
        stripes(d)
        ctext(d, "BENCH FULL?", W / 2, 250, F(118), Y, 6)
        bench(d, 6, y=1000, cols=[WH, (200, 205, 215)] * 3)
        stamp(img, "FULL", 680, 560, 0.75 * max(0.05, min(1, pop(t / 0.3))))
        d = ImageDraw.Draw(img)
        if t > 0.9:
            k = min(1, (t - 0.9) / 0.6)
            arrow(d, 640, 640 - 330 * k, 1260)
            house(d, 200, 1250, 0.9 * max(0.05, min(1, pop((t - 0.9) / 0.35))))
        person(d, 880, 1250, 1.5, Y)
    elif t < s3:  # PROBLEM: 1 hour wait
        stripes(d); k = t - s2
        ctext(d, "1 GHANTA?", W / 2, 260, F(120), RED, 6)
        clock(d, W / 2, 640, 210, t * 2.5)
        for i in range(4):
            bench_guy(d, 220 + i * 210, 1150, 1.1, slump=min(1, k / 1.5), col=WH)
    elif t < s6:  # SOLUTION on yellow
        d = yellow(img)
        logo(img, 'i', 170, 140, 250)
        if t < s4:
            k = t - s3; dur = s4 - s3
            ctext(d, "Scan karo" if k < dur * 0.45 else "Token mil gaya!", W / 2 + 70, 250, F(70), INK)
            wall_poster(d, 320, 800, 0.85 * max(0.05, min(1, pop(k / 0.3))))
            if k < dur * 0.45:
                phone(img, 790, 800, 0.55 + 0.08 * pop(k / 0.3), browser(k, k > dur * 0.3))
            else:
                phone(img, 790, 800, 0.62, L16.token_screen(k - dur * 0.45))
            d = ImageDraw.Draw(img)
            if k > dur * 0.6:
                badge(d, "No app download", W / 2, 1300, pop((k - dur * 0.6) / 0.3), fill=GREEN, fs=60)
        elif t < s5:
            k = t - s4; dur = s5 - s4
            seg = dur / 4; n = max(1, 4 - int(k / seg))
            ctext(d, "Ghar se LIVE", W / 2 + 70, 250, F(70), INK)
            home_guy(d, 330, 1050, 1.0)
            chai(d, 330, 1230)
            phone(img, 720, 800, 0.66, counter(n, k, seg, "Token #21"))
        else:
            k = t - s5
            ctext(d, "Seedha kursi pe!", W / 2 + 70, 250, F(76), INK)
            chair(d, W / 2, 1060, 1.4 * max(0.05, min(1, pop(k / 0.3))))
            if k > 0.2: person(d, W / 2, 890, 1.7 * max(0.05, min(1, pop((k - 0.2) / 0.3))), WH)
            badge(d, "Baari aa gayi!", W / 2, 1320, pop((k - 0.4) / 0.3) if k > 0.4 else 0, fill=GREEN, fs=64)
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
        for tt in [0.1, 1.8, 3.8, 5.6, 7.5, 9.5, 11.0, 13.0, 15.0, 17.0]:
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
