"""2026-12-06 8 PM customer reel: 'Aaj Sunday salon gaye? Kitna wait kiya?'
Sun + 'AAJ SUNDAY' + full bench + 'Kitna wait?' -> Sunday timeline bar with red 'BENCH PE' chunk eating the day ->
link TOKEN LO -> Token #14 'Ghar se hi!' -> sofa + TV + phone LIVE aage 4..1 -> 'Aage 1 bacha? Tab niklo' + chair ->
logo + token link bio mein + unhe batao.
Usage: python3 r2026-12-06-2000.py frames OUTDIR [timing.json] | python3 r2026-12-06-2000.py render out.mp4 [timing.json]
"""
import sys, json, math, subprocess, importlib.util, os
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__))
def _load(name, fn):
    s = importlib.util.spec_from_file_location(name, f'{HERE}/{fn}'); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
L = _load('lib', 'r2026-11-26-1600.py'); L2 = _load('lib2', 'r2026-11-28-2000.py'); L3 = _load('lib3', 'r2026-11-30-2000.py')
L4 = _load('lib4', 'r2026-12-02-2000.py'); L5 = _load('lib5', 'r2026-12-04-2000.py')
W, H, FPS, Y, INK, WH, GREY, F = L.W, L.H, L.FPS, L.Y, L.INK, L.WH, L.GREY, L.F
pop, ctext, logo, phone, bubble, person, captions = L.pop, L.ctext, L.logo, L.phone, L.bubble, L.person, L.captions
stripes, yellow, chair = L2.stripes, L2.yellow, L2.chair
cen, counter, browser = L3.cen, L3.counter, L3.browser
bench, badge = L4.bench, L4.badge
salon_icon = L5.salon_icon
RED = (226, 64, 64); GREEN = (40, 160, 80); BLUE = (70, 110, 190)

LINES = [
    "Aaj Sunday salon gaye?|Kitna wait kiya?",
    "Aadha Sunday...|salon ki bench pe gaya.",
    "Agli baar...|ghar se token lo.",
    "Sofa pe baitho,|live dekho...|aage kitne log.",
    "Aage 1 bacha? Tab niklo...|seedha kursi pe!",
    "Token link bio mein.|Aapka salon list pe nahi?|Unhe batao!",
]
DEFAULT_T = [[0.0, 2.8], [2.8, 5.4], [5.4, 7.6], [7.6, 10.8], [10.8, 13.4], [13.4, 17.2]]

def groups(T):
    out = []
    for li, (line, (a, b)) in enumerate(zip(LINES, T)):
        gs = line.split('|'); tot = sum(len(g) + 3 for g in gs); t = a
        for g in gs:
            dt = (b - a) * (len(g) + 3) / tot; out.append((t, t + dt, g, li)); t += dt
    return out

def sun(d, cx, cy, r, t):
    for i in range(12):
        a = i / 12 * 2 * math.pi + t * 0.8
        d.line([(cx + math.cos(a) * r * 1.25, cy + math.sin(a) * r * 1.25), (cx + math.cos(a) * r * 1.6, cy + math.sin(a) * r * 1.6)], fill=Y, width=int(r * 0.16))
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=Y)

def timeline(d, cy, v):
    """Sunday 10AM..8PM bar; red 'BENCH PE' chunk grows to v (0..1) of 50%"""
    x0, x1 = 90, W - 90
    d.rounded_rectangle((x0, cy - 70, x1, cy + 70), 36, fill=WH)
    for i, lab in enumerate(["10AM", "1PM", "4PM", "8PM"]):
        x = x0 + 40 + i * (x1 - x0 - 80) / 3
        cen(d, lab, x, cy + 95, F(40, False), WH)
    w = (x1 - x0 - 16) * 0.5 * v
    xs = x0 + (x1 - x0) * 0.22
    if w > 4:
        d.rounded_rectangle((xs, cy - 58, xs + w, cy + 58), 30, fill=RED)
        if v > 0.55: cen(d, "BENCH PE", xs + w / 2, cy - 30, F(int(52 * min(1, (v - 0.55) / 0.3 + 0.2))), WH)

def sofa(d, cx, cy, s=1.0, col=(150, 90, 70)):
    d.rounded_rectangle((cx - 260 * s, cy - 150 * s, cx + 260 * s, cy + 10 * s), int(40 * s), fill=col)
    d.rounded_rectangle((cx - 300 * s, cy - 40 * s, cx + 300 * s, cy + 90 * s), int(36 * s), fill=tuple(max(0, c - 25) for c in col))
    for x in (-310, 250):
        d.rounded_rectangle((cx + x * s, cy - 90 * s, cx + (x + 60) * s, cy + 90 * s), int(28 * s), fill=col)
    for x in (-240, 220):
        d.rectangle((cx + x * s, cy + 90 * s, cx + (x + 20) * s, cy + 130 * s), fill=INK)

def tv(d, cx, cy, s, t):
    d.rounded_rectangle((cx - 170 * s, cy - 110 * s, cx + 170 * s, cy + 110 * s), int(18 * s), fill=INK)
    d.rounded_rectangle((cx - 155 * s, cy - 95 * s, cx + 155 * s, cy + 95 * s), int(12 * s), fill=BLUE)
    # little cricket pitch on the TV
    d.rectangle((cx - 30 * s, cy - 70 * s, cx + 30 * s, cy + 70 * s), fill=(200, 180, 120))
    bx = cx + math.sin(t * 5) * 20 * s; d.ellipse((bx - 9 * s, cy - 20 * s - 9 * s, bx + 9 * s, cy - 20 * s + 9 * s), fill=RED)
    d.rectangle((cx - 8 * s, cy + 110 * s, cx + 8 * s, cy + 150 * s), fill=INK)
    d.rounded_rectangle((cx - 80 * s, cy + 145 * s, cx + 80 * s, cy + 165 * s), int(8 * s), fill=INK)

def token_screen(k):
    def content(dd, Lr, pw, ph):
        cen(dd, "Aapka token", pw / 2, 200, F(48), GREY)
        sc = pop(k / 0.3); f = F(max(10, int(190 * sc)))
        b = dd.textbbox((0, 0), "#14", font=f); dd.text((pw / 2 - (b[2] + b[0]) / 2, 420 - (b[3] + b[1]) / 2), "#14", font=f, fill=INK)
        dd.rounded_rectangle((90, 580, pw - 90, 660), 40, fill=GREEN); cen(dd, "Confirmed", pw / 2, 590, F(44), WH)
        cen(dd, "No app download", pw / 2, 720, F(36, False), GREY)
    return content

def house(d, cx, cy, s):
    d.polygon([(cx - 150 * s, cy - 20 * s), (cx, cy - 150 * s), (cx + 150 * s, cy - 20 * s)], fill=RED)
    d.rectangle((cx - 115 * s, cy - 20 * s, cx + 115 * s, cy + 130 * s), fill=WH, outline=INK, width=max(2, int(7 * s)))
    d.rectangle((cx - 30 * s, cy + 40 * s, cx + 30 * s, cy + 130 * s), fill=INK)

def frame(t, T, G):
    img = Image.new('RGBA', (W, H), INK + (255,)); d = ImageDraw.Draw(img)
    s1, s2, s3, s4, s5, s6 = [a for a, b in T]
    if t < s2:  # HOOK: Sunday sun + full bench + 'Kitna wait?'
        stripes(d)
        ctext(d, "AAJ SUNDAY...", W / 2, 220, F(100), Y, 6)
        sun(d, 250, 520, 90 * (0.9 + 0.1 * pop(t / 0.3)), t)
        salon_icon(d, 740, 560, 1.15)
        bench(d, 7, cols=[WH] * 6 + [Y])
        badge(d, "Kitna wait kiya?", W / 2, 1270, 0.85 + 0.15 * pop(t / 0.35) + 0.03 * math.sin(t * 9))
    elif t < s3:  # PROBLEM: half the Sunday eaten by the bench
        stripes(d); k = t - s2; dur = s3 - s2
        ctext(d, "AADHA SUNDAY...", W / 2, 220, F(96), RED, 6, WH)
        timeline(d, 470, min(1, k / (dur * 0.6)))
        bench(d, 7, cols=[WH] * 6 + [Y])
        if k > dur * 0.45:
            bubble(img, "Mera Sunday gaya!", 640, 820, pop((k - dur * 0.45) / 0.25) * 0.85, dark=False, fs=52)
    elif t < s6:  # SOLUTION on yellow
        d = yellow(img)
        logo(img, 'i', 170, 140, 250)
        if t < s4:  # link -> token from home
            k = t - s3; dur = s4 - s3
            if k < dur * 0.45:
                ctext(d, "Agli baar...", W / 2 + 70, 250, F(70), INK)
                phone(img, W / 2, 880, 0.85 + 0.15 * pop(k / 0.3), browser(k, k > dur * 0.25))
            else:
                kk = k - dur * 0.45
                ctext(d, "Ghar se hi!", W / 2 + 70, 250, F(72), INK)
                phone(img, W / 2 - 110, 880, 0.95, token_screen(kk))
                house(d, 860, 1000, 1.0 * max(0.05, min(1, pop(kk / 0.3))))
        elif t < s5:  # sofa + TV + live counter dropping
            k = t - s4; dur = s5 - s4
            seg = dur / 4; n = max(1, 4 - int(k / seg))
            ctext(d, "Sofa pe, LIVE", W / 2 + 70, 250, F(70), INK)
            tv(d, 270, 520, 0.9, k)
            sofa(d, 290, 1110, 0.75)
            person(d, 290, 1010, 1.3, INK)
            phone(img, 790, 860, 0.68, counter(n, k, seg, "Token #14"))
        else:  # aage 1 -> chair
            k = t - s5; dur = s6 - s5
            ctext(d, "Seedha kursi pe!", W / 2 + 70, 250, F(68), INK)
            salon_icon(d, W / 2, 560, 1.1)
            chair(d, W / 2, 1000, 1.4 * max(0.05, min(1, pop(k / 0.3))))
            if k > 0.2: person(d, W / 2, 830, 1.7 * max(0.05, min(1, pop((k - 0.2) / 0.3))), WH)
            badge(d, "Aapki baari!", W / 2, 1290, pop((k - 0.35) / 0.3) if k > 0.35 else 0, fill=GREEN, fs=62)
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
        for tt in [0.0, 1.5, 3.0, 4.8, 5.8, 7.0, 8.5, 10.5, 12.5, 14.0, 16.0]:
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
