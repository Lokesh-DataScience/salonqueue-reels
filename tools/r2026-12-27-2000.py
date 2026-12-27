"""2026-12-27 reel (drafted for Mon 28 Dec 8 PM), customer: 'Salon jaane se pehle... ek second ruko!'
Hook: guy at his front door + red octagon 'RUKO!' sign + phone 'pehle line check' ->
problem: arrived, bench full, clock spinning, '1 GHANTA GAYA' ->
yellow demo: phone browser -> token (no app download) -> home + chai, LIVE aage 4..1 -> chair 'seedha kursi pe' ->
CTA logo + token link bio mein + apne salon ko batao.
Usage: python3 r2026-12-27-2000.py frames OUTDIR [timing.json] | python3 r2026-12-27-2000.py render out.mp4 [timing.json]
"""
import sys, json, subprocess, importlib.util, os
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__))
def _load(name, fn):
    s = importlib.util.spec_from_file_location(name, f'{HERE}/{fn}'); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
L = _load('lib', 'r2026-11-26-1600.py'); L2 = _load('lib2', 'r2026-11-28-2000.py'); L3 = _load('lib3', 'r2026-11-30-2000.py')
L4 = _load('lib4', 'r2026-12-02-2000.py'); L12 = _load('lib12', 'r2026-12-12-2000.py'); L16 = _load('lib16', 'r2026-12-16-2000.py')
W, H, FPS, Y, INK, WH, F = L.W, L.H, L.FPS, L.Y, L.INK, L.WH, L.F
pop, ctext, logo, phone, person, captions, clock = L.pop, L.ctext, L.logo, L.phone, L.person, L.captions, L.clock
stripes, yellow, chair, chai = L2.stripes, L2.yellow, L2.chair, L2.chai
counter, browser = L3.counter, L3.browser
badge, bench = L4.badge, L4.bench
bench_guy, home_guy = L12.bench_guy, L12.home_guy
RED = (226, 64, 64); GREEN = (40, 160, 80)

LINES = [
    "Salon jaane se pehle...|ek second ruko!",
    "Wahan pahunche, bench full...|ek ghanta gaya.",
    "Ghar se hi token lo...|no app download.",
    "Phone pe live dekho...|aage kitne log.",
    "Aage ek bacha?|Tab niklo...|seedha kursi pe!",
    "Token link bio mein...|apne salon ko bhi batao!",
]
DEFAULT_T = [[0.0, 2.6], [2.6, 5.4], [5.4, 8.0], [8.0, 10.8], [10.8, 14.0], [14.0, 17.0]]

def groups(T):
    out = []
    for li, (line, (a, b)) in enumerate(zip(LINES, T)):
        gs = line.split('|'); tot = sum(len(g) + 3 for g in gs); t = a
        for g in gs:
            dt = (b - a) * (len(g) + 3) / tot; out.append((t, t + dt, g, li)); t += dt
    return out

def stop_sign(d, cx, cy, r):
    import math
    pts = [(cx + r * math.cos(math.radians(22.5 + 45 * i)), cy + r * math.sin(math.radians(22.5 + 45 * i))) for i in range(8)]
    d.polygon(pts, fill=WH)
    pts2 = [(cx + r * 0.88 * math.cos(math.radians(22.5 + 45 * i)), cy + r * 0.88 * math.sin(math.radians(22.5 + 45 * i))) for i in range(8)]
    d.polygon(pts2, fill=RED)
    if r > 40: ctext(d, "RUKO!", cx, cy, F(int(r * 0.52)), WH)

def door(d, cx, cy):
    d.rectangle((cx - 190, cy - 420, cx + 190, cy + 260), fill=(44, 50, 66))
    d.rectangle((cx - 160, cy - 390, cx + 160, cy + 260), fill=(120, 84, 52))
    d.rectangle((cx - 130, cy - 360, cx + 130, cy - 80), outline=(92, 62, 38), width=8)
    d.rectangle((cx - 130, cy - 40, cx + 130, cy + 220), outline=(92, 62, 38), width=8)
    d.ellipse((cx + 100, cy - 30, cx + 130, cy), fill=Y)
    ctext(d, "GHAR", cx, cy - 470, F(56), WH)

def frame(t, T, G):
    img = Image.new('RGBA', (W, H), INK + (255,)); d = ImageDraw.Draw(img)
    s1, s2, s3, s4, s5, s6 = [a for a, b in T]
    if t < s2:  # HOOK: about to leave home -> RUKO!
        stripes(d)
        door(d, 300, 1000)
        person(d, 300 + 260 * min(1, t / 0.6), 1190, 1.15, WH)
        stop_sign(d, 760, 560, max(1, 230 * min(1, pop(max(0, t - 0.05) / 0.3))))
        if t > 0.9:
            q = min(1, pop((t - 0.9) / 0.3))
            ctext(d, "Pehle line", 760, 900, F(max(10, int(72 * q))), Y)
            ctext(d, "check karo!", 760, 985, F(max(10, int(72 * q))), Y)
    elif t < s3:  # PROBLEM: arrived, bench full, an hour gone
        stripes(d); k = t - s2
        ctext(d, "BENCH FULL...", W / 2, 230, F(100), WH)
        clock(d, W / 2, 620, 190, t * 3)
        for i in range(4):
            bench_guy(d, 220 + i * 210, 1150, 1.1, slump=min(1, k / 1.2), col=WH)
        if k > 1.0:
            badge(d, "1 GHANTA GAYA", W / 2, 880, pop((k - 1.0) / 0.3), fill=RED, fs=72)
    elif t < s6:  # SOLUTION on yellow
        d = yellow(img)
        logo(img, 'i', 170, 140, 250)
        if t < s4:
            k = t - s3; dur = s4 - s3
            ctext(d, "Ghar se token" if k < dur * 0.45 else "Token mil gaya!", W / 2 + 70, 250, F(70), INK)
            if k < dur * 0.45:
                phone(img, W / 2, 800, 0.62 + 0.06 * pop(k / 0.3), browser(k, k > dur * 0.3))
            else:
                phone(img, W / 2, 800, 0.66, L16.token_screen(k - dur * 0.45))
            d = ImageDraw.Draw(img)
            if k > dur * 0.5:
                badge(d, "No app download", W / 2, 1320, pop((k - dur * 0.5) / 0.3), fill=GREEN, fs=60)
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
            badge(d, "Zero wait!", W / 2, 1320, pop((k - 0.4) / 0.3) if k > 0.4 else 0, fill=GREEN, fs=64)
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
        for tt in [0.1, 1.8, 3.0, 4.6, 6.0, 7.5, 9.5, 12.0, 15.0, 17.0]:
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
