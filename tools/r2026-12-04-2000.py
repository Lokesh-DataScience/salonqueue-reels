"""2026-12-04 8 PM customer reel: 'Office se nikle... aur salon mein aage 9 log?'
Office building 7:30 PM + tired guy with bag + bench 'Aage 9 log!' -> clock '1 GHANTA?' + 'Ghar kab jaunga?' ->
link TOKEN LO tap -> Token #21 (no app) -> route map office->salon with moving dot + LIVE aage 4..1 ->
'Aapki baari!' + chair 'seedha kursi pe' -> logo + token link bio mein + unhe batao.
Reuses helpers from r2026-11-26-1600.py, r2026-11-28-2000.py, r2026-11-30-2000.py, r2026-12-02-2000.py.
Usage: python3 r2026-12-04-2000.py frames OUTDIR [timing.json] | python3 r2026-12-04-2000.py render out.mp4 [timing.json]
"""
import sys, json, math, subprocess, importlib.util, os
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__))
def _load(name, fn):
    s = importlib.util.spec_from_file_location(name, f'{HERE}/{fn}'); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
L = _load('lib', 'r2026-11-26-1600.py'); L2 = _load('lib2', 'r2026-11-28-2000.py'); L3 = _load('lib3', 'r2026-11-30-2000.py')
L4 = _load('lib4', 'r2026-12-02-2000.py')
W, H, FPS, Y, INK, WH, GREY, F = L.W, L.H, L.FPS, L.Y, L.INK, L.WH, L.GREY, L.F
ease, pop, ctext, logo, phone, bubble, person, captions = L.ease, L.pop, L.ctext, L.logo, L.phone, L.bubble, L.person, L.captions
stripes, yellow, chair = L2.stripes, L2.yellow, L2.chair
cen, counter, browser = L3.cen, L3.counter, L3.browser
bench, badge = L4.bench, L4.badge
RED = (226, 64, 64); GREEN = (40, 160, 80); LG = (225, 228, 235); BLUE = (70, 110, 190)

LINES = [
    "Office se nikle...|aur salon mein|aage 9 log?",
    "Thake hue...|bench pe ek ghanta?|Nahi yaar.",
    "Office se nikalte hi...|phone se token lo.",
    "Raste mein live dekho...|aage kitne log.",
    "Pahunche...|aur seedha kursi pe!",
    "Token link bio mein.|Aapka salon list pe nahi?|Unhe batao!",
]
DEFAULT_T = [[0.0, 2.6], [2.6, 5.4], [5.4, 8.0], [8.0, 11.2], [11.2, 13.4], [13.4, 17.2]]

def groups(T):
    out = []
    for li, (line, (a, b)) in enumerate(zip(LINES, T)):
        gs = line.split('|'); tot = sum(len(g) + 3 for g in gs); t = a
        for g in gs:
            dt = (b - a) * (len(g) + 3) / tot; out.append((t, t + dt, g, li)); t += dt
    return out

def office(d, cx, cy, s=1.0, lit=True):
    """office building with windows"""
    w, h = 300 * s, 420 * s
    d.rectangle((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), fill=(70, 78, 100))
    d.rectangle((cx - w / 2 - 12 * s, cy - h / 2 - 20 * s, cx + w / 2 + 12 * s, cy - h / 2), fill=(90, 98, 122))
    for r in range(6):
        for c in range(3):
            x = cx - w / 2 + 40 * s + c * 85 * s; y = cy - h / 2 + 30 * s + r * 62 * s
            on = lit and (r * 3 + c) % 4 != 1
            d.rectangle((x, y, x + 50 * s, y + 38 * s), fill=Y if on else (45, 50, 66))
    d.rectangle((cx - 40 * s, cy + h / 2 - 70 * s, cx + 40 * s, cy + h / 2), fill=INK)

def tired(d, cx, cy, s=1.0):
    """person with office bag"""
    person(d, cx, cy, s, WH)
    d.rounded_rectangle((cx + 30 * s, cy - 5 * s, cx + 95 * s, cy + 50 * s), int(10 * s), fill=(150, 100, 60))
    d.arc((cx + 42 * s, cy - 25 * s, cx + 82 * s, cy + 10 * s), 180, 360, fill=(150, 100, 60), width=max(2, int(7 * s)))

def salon_icon(d, cx, cy, s=1.0):
    """small salon front with barber pole"""
    d.rounded_rectangle((cx - 110 * s, cy - 80 * s, cx + 110 * s, cy + 90 * s), int(14 * s), fill=WH, outline=INK, width=int(7 * s))
    d.rectangle((cx - 120 * s, cy - 110 * s, cx + 120 * s, cy - 70 * s), fill=RED)
    for i in range(6):
        x = cx - 120 * s + i * 40 * s; d.rectangle((x, cy - 110 * s, x + 20 * s, cy - 70 * s), fill=WH)
    d.rectangle((cx - 30 * s, cy + 10 * s, cx + 30 * s, cy + 90 * s), fill=INK)
    d.rounded_rectangle((cx + 55 * s, cy - 50 * s, cx + 80 * s, cy + 40 * s), int(10 * s), fill=WH, outline=INK, width=int(4 * s))
    for k in range(3):
        y = cy - 40 * s + k * 28 * s; d.line([(cx + 58 * s, y + 14 * s), (cx + 77 * s, y)], fill=RED, width=int(6 * s))

PATH = [(190, 560), (360, 470), (540, 600), (720, 470), (890, 560)]
def path_pt(u):
    u = max(0, min(1, u)); n = len(PATH) - 1; i = min(n - 1, int(u * n)); f = u * n - i
    (x0, y0), (x1, y1) = PATH[i], PATH[i + 1]; return x0 + (x1 - x0) * f, y0 + (y1 - y0) * f

def route(d, u):
    d.rounded_rectangle((60, 360, W - 60, 760), 40, fill=WH, outline=INK, width=8)
    for i in range(80):
        a, b = path_pt(i / 80), path_pt((i + 0.5) / 80)
        d.line([a, b], fill=GREY if i / 80 > u else BLUE, width=14)
    office(d, 160, 520, 0.32); cen(d, "Office", 160, 620, F(38), INK)
    salon_icon(d, 920, 520, 0.55); cen(d, "Salon", 920, 620, F(38), INK)
    x, y = path_pt(u)
    d.ellipse((x - 34, y - 34, x + 34, y + 34), fill=Y, outline=INK, width=7)
    person(d, x, y + 22, 0.38, INK)

def token_screen(k):
    def content(dd, Lr, pw, ph):
        cen(dd, "Aapka token", pw / 2, 200, F(48), GREY)
        sc = pop(k / 0.3); f = F(max(10, int(190 * sc)))
        b = dd.textbbox((0, 0), "#21", font=f); dd.text((pw / 2 - (b[2] + b[0]) / 2, 420 - (b[3] + b[1]) / 2), "#21", font=f, fill=INK)
        dd.rounded_rectangle((90, 580, pw - 90, 660), 40, fill=GREEN); cen(dd, "Confirmed", pw / 2, 590, F(44), WH)
        cen(dd, "No app download", pw / 2, 720, F(36, False), GREY)
    return content

def frame(t, T, G):
    img = Image.new('RGBA', (W, H), INK + (255,)); d = ImageDraw.Draw(img)
    s1, s2, s3, s4, s5, s6 = [a for a, b in T]
    if t < s2:  # HOOK: office at night + tired guy + long bench, all in frame 1
        stripes(d)
        ctext(d, "OFFICE KE BAAD...", W / 2, 220, F(92), Y, 6)
        office(d, 300, 610, 0.95 + 0.05 * pop(t / 0.3))
        badge(d, "7:30 PM", 300, 360, 1.0, fill=WH, fg=INK, fs=52)
        tired(d, 720, 760, 2.2 + 0.05 * math.sin(t * 6))
        bench(d, 7, cols=[WH] * 6 + [Y])
        badge(d, "Aage 9 log!", W / 2, 1270, 0.85 + 0.15 * pop(t / 0.35) + 0.03 * math.sin(t * 9))
    elif t < s3:  # PROBLEM: tired + 1 GHANTA?
        stripes(d); k = t - s2; dur = s3 - s2
        ctext(d, "THAKE HUE...", W / 2, 220, F(96), RED, 6, WH)
        L.clock(d, W / 2 - 290, 520, 130, k * 3)
        ctext(d, "1 GHANTA?", W / 2 + 140, 520, F(int(88 * min(1, pop(k / 0.3)))), WH, 5)
        bench(d, 7, cols=[WH] * 6 + [Y])
        if k > dur * 0.35:
            bubble(img, "Ghar kab jaunga?", 700, 830, pop((k - dur * 0.35) / 0.25) * 0.85, dark=False, fs=52)
    elif t < s6:  # SOLUTION on yellow
        d = yellow(img)
        logo(img, 'i', 170, 140, 250)
        if t < s4:  # link -> token
            k = t - s3; dur = s4 - s3
            if k < dur * 0.45:
                ctext(d, "Phone se token lo", W / 2 + 70, 250, F(64), INK)
                phone(img, W / 2, 880, 0.85 + 0.15 * pop(k / 0.3), browser(k, k > dur * 0.25))
            else:
                kk = k - dur * 0.45
                ctext(d, "Office se hi!", W / 2 + 70, 250, F(70), INK)
                phone(img, W / 2 - 110, 880, 0.95, token_screen(kk))
                office(d, 860, 1050, 0.6 * max(0.05, min(1, pop(kk / 0.3))))
        elif t < s5:  # route map + live counter dropping
            k = t - s4; dur = s5 - s4
            u = min(1, k / (dur * 0.95))
            n = max(1, 4 - int(u * 4))
            seg = dur / 4
            ctext(d, "Raste mein LIVE", W / 2 + 70, 250, F(66), INK)
            route(d, u)
            phone(img, W / 2, 1075, 0.7, counter(n, k, seg, "Token #21"))
        else:  # aapki baari -> chair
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
        for tt in [0.0, 1.5, 3.0, 4.6, 5.8, 7.4, 8.5, 10.5, 12.5, 14.0, 16.0]:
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
