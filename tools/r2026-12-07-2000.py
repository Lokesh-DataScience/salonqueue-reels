"""2026-12-07 8 PM customer reel: 'Kal subah haircut ka plan? Pehle ye dekho.'
Night + moon + ringing alarm clock + 'Haircut ka plan?' -> salon bench full + spinning clock + 'Office late!' ->
link TOKEN LO -> Token #6 'Ghar se hi!' -> chai + phone LIVE aage 4..1 -> chair + 'Time pe office!' ->
logo + token link bio mein + unhe batao.
Usage: python3 r2026-12-07-2000.py frames OUTDIR [timing.json] | python3 r2026-12-07-2000.py render out.mp4 [timing.json]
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
RED = (226, 64, 64); GREEN = (40, 160, 80); BLUE = (70, 110, 190)

LINES = [
    "Kal subah haircut ka plan?|Pehle ye dekho.",
    "Warna salon pe line...|aur office late!",
    "Subah ghar se...|token lo.",
    "Chai piyo, ready ho,|live dekho...|aage kitne log.",
    "Aage 1 bacha? Tab niklo...|haircut bhi, office bhi!",
    "Token link bio mein.|Aapka salon list pe nahi?|Unhe batao!",
]
DEFAULT_T = [[0.0, 2.8], [2.8, 5.2], [5.2, 7.3], [7.3, 10.6], [10.6, 13.3], [13.3, 17.1]]

def groups(T):
    out = []
    for li, (line, (a, b)) in enumerate(zip(LINES, T)):
        gs = line.split('|'); tot = sum(len(g) + 3 for g in gs); t = a
        for g in gs:
            dt = (b - a) * (len(g) + 3) / tot; out.append((t, t + dt, g, li)); t += dt
    return out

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

def stars(d, t):
    for i, (x, y) in enumerate([(120, 330), (330, 420), (560, 360), (880, 330), (990, 470), (700, 470), (200, 560)]):
        r = 6 + 3 * math.sin(t * 4 + i)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(245, 240, 220))

def token_screen(k):
    def content(dd, Lr, pw, ph):
        cen(dd, "Aapka token", pw / 2, 200, F(48), GREY)
        sc = pop(k / 0.3); f = F(max(10, int(190 * sc)))
        b = dd.textbbox((0, 0), "#6", font=f); dd.text((pw / 2 - (b[2] + b[0]) / 2, 420 - (b[3] + b[1]) / 2), "#6", font=f, fill=INK)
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
    if t < s2:  # HOOK: night, moon, ringing alarm, 'Haircut ka plan?'
        stars(d, t)
        moon(d, 880, 560, 80, INK)
        ctext(d, "KAL SUBAH...", W / 2, 220, F(104), Y, 6)
        alarm(d, W / 2 - 60, 760, 200 * (0.85 + 0.15 * pop(t / 0.3)), t, 8, 0)
        badge(d, "Haircut ka plan?", W / 2, 1180, 0.85 + 0.15 * pop(t / 0.35) + 0.03 * math.sin(t * 9))
    elif t < s3:  # PROBLEM: bench full, clock running, office late
        stripes(d); k = t - s2; dur = s3 - s2
        ctext(d, "SALON PE LINE...", W / 2, 220, F(92), RED, 6, WH)
        mm = min(59, int(k / dur * 140)) % 60; hh = 10 + int(k / dur * 140) // 60
        alarm(d, 300, 520, 140, t, hh, mm, ring=False, rim=RED)
        office(d, 800, 540, 0.75)
        bench(d, 7, cols=[WH] * 6 + [Y])
        if k > dur * 0.4:
            badge(d, "Office late!", W / 2, 1290, pop((k - dur * 0.4) / 0.25) * 0.95 + 0.03 * math.sin(t * 12))
    elif t < s6:  # SOLUTION on yellow
        d = yellow(img)
        logo(img, 'i', 170, 140, 250)
        if t < s4:  # link -> token from home
            k = t - s3; dur = s4 - s3
            if k < dur * 0.45:
                ctext(d, "Subah ghar se...", W / 2 + 70, 250, F(66), INK)
                phone(img, W / 2, 880, 0.85 + 0.15 * pop(k / 0.3), browser(k, k > dur * 0.25))
            else:
                kk = k - dur * 0.45
                ctext(d, "Ghar se hi!", W / 2 + 70, 250, F(72), INK)
                phone(img, W / 2 - 110, 880, 0.95, token_screen(kk))
                house(d, 860, 1000, 1.0 * max(0.05, min(1, pop(kk / 0.3))))
        elif t < s5:  # chai + live counter
            k = t - s4; dur = s5 - s4
            seg = dur / 4; n = max(1, 4 - int(k / seg))
            ctext(d, "Chai + LIVE", W / 2 + 70, 250, F(72), INK)
            d.ellipse((80, 1060, 440, 1130), fill=(225, 175, 10))
            chai(d, 260, 1000)
            alarm(d, 260, 620, 110, t, 8, int(min(59, k / dur * 30)), ring=False, rim=INK)
            phone(img, 760, 860, 0.68, counter(n, k, seg, "Token #6"))
        else:  # aage 1 -> chair + office on time
            k = t - s5; dur = s6 - s5
            ctext(d, "Seedha kursi pe!", W / 2 + 70, 250, F(68), INK)
            salon_icon(d, W / 2 - 170, 560, 0.95)
            office(d, 830, 560, 0.55)
            chair(d, W / 2, 1000, 1.4 * max(0.05, min(1, pop(k / 0.3))))
            if k > 0.2: person(d, W / 2, 830, 1.7 * max(0.05, min(1, pop((k - 0.2) / 0.3))), WH)
            badge(d, "Time pe office!", W / 2, 1290, pop((k - 0.35) / 0.3) if k > 0.35 else 0, fill=GREEN, fs=62)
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
