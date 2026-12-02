"""2026-12-02 8 PM customer reel: 'Shaadi mein jaana hai... aur salon mein itni lambi line?'
Wedding invite + long salon bench (aage 9 log) -> clock 1 GHANTA + 'Late ho jaunga!' -> link TOKEN LO tap -> Token #12 (no app)
-> LIVE aage 3/2 + chai 'tab tak ready ho jao' -> aage 1 'Ab niklo!' -> chair 'seedha kursi pe' -> logo + token link bio mein + unhe batao.
Reuses helpers from r2026-11-26-1600.py, r2026-11-28-2000.py, r2026-11-30-2000.py.
Usage: python3 r2026-12-02-2000.py frames OUTDIR [timing.json] | python3 r2026-12-02-2000.py render out.mp4 [timing.json]
"""
import sys, json, math, subprocess, importlib.util, os
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__))
def _load(name, fn):
    s = importlib.util.spec_from_file_location(name, f'{HERE}/{fn}'); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
L = _load('lib', 'r2026-11-26-1600.py'); L2 = _load('lib2', 'r2026-11-28-2000.py'); L3 = _load('lib3', 'r2026-11-30-2000.py')
W, H, FPS, Y, INK, WH, GREY, F = L.W, L.H, L.FPS, L.Y, L.INK, L.WH, L.GREY, L.F
ease, pop, ctext, logo, phone, bubble, person, captions = L.ease, L.pop, L.ctext, L.logo, L.phone, L.bubble, L.person, L.captions
stripes, yellow, chair, chai = L2.stripes, L2.yellow, L2.chair, L2.chai
cen, counter, browser = L3.cen, L3.counter, L3.browser
RED = (226, 64, 64); GREEN = (40, 160, 80); LG = (225, 228, 235)
MAROON = (140, 24, 48); CREAM = (255, 244, 220); GOLD = (214, 160, 40)

LINES = [
    "Shaadi mein jaana hai...|aur salon mein|itni lambi line?",
    "Wedding season mein|bench pe ghanta bhar wait...|nahi yaar.",
    "Ghar se token lo...|link ya QR,|no app download.",
    "Phone pe live dekho,|aage kitne log.|Tab tak ready ho jao.",
    "Aage ek bacha?|Ab niklo,|seedha kursi pe.",
    "Token link bio mein.|Aapka salon list pe nahi?|Unhe batao!",
]
DEFAULT_T = [[0.0, 2.5], [2.5, 5.6], [5.6, 8.4], [8.4, 11.4], [11.4, 13.8], [13.8, 17.6]]

def groups(T):
    out = []
    for li, (line, (a, b)) in enumerate(zip(LINES, T)):
        gs = line.split('|'); tot = sum(len(g) + 3 for g in gs); t = a
        for g in gs:
            dt = (b - a) * (len(g) + 3) / tot; out.append((t, t + dt, g, li)); t += dt
    return out

def invite(img, cx, cy, s, ang=-6):
    """wedding invitation card"""
    def fn(d, Lr):
        d.rounded_rectangle((10, 10, 610, 390), 28, fill=CREAM, outline=MAROON, width=14)
        d.rounded_rectangle((40, 40, 580, 360), 18, outline=GOLD, width=5)
        for x in (70, 550):
            for y in (70, 330): d.ellipse((x - 14, y - 14, x + 14, y + 14), fill=GOLD)
        f = F(70); b = d.textbbox((0, 0), "SHAADI", font=f); d.text((310 - (b[2] + b[0]) / 2, 80), "SHAADI", font=f, fill=MAROON)
        f = F(40, False); b = d.textbbox((0, 0), "mein aapka swagat hai", font=f); d.text((310 - (b[2] + b[0]) / 2, 180), "mein aapka swagat hai", font=f, fill=INK)
        d.rounded_rectangle((150, 250, 470, 320), 35, fill=MAROON)
        f = F(40); b = d.textbbox((0, 0), "Aaj 7 PM", font=f); d.text((310 - (b[2] + b[0]) / 2, 285 - (b[3] + b[1]) / 2), "Aaj 7 PM", font=f, fill=CREAM)
    r = L.scaled_layer(fn, s, cx, cy, (620, 400))
    if r:
        lay, pos = r
        lay = lay.rotate(ang, resample=Image.BICUBIC, expand=True)
        img.alpha_composite(lay, (int(cx - lay.width / 2), int(cy - lay.height / 2)))

def bench(d, n, y=1060, cols=None, col=(120, 90, 60)):
    d.rounded_rectangle((90, y, 990, y + 40), 16, fill=col)
    for x in (150, 930): d.rectangle((x - 14, y + 40, x + 14, y + 140), fill=col)
    for i in range(n):
        person(d, 160 + i * 128, y - 40, 1.15, (cols or [WH] * 7)[i % 7])

def badge(d, txt, cx, cy, s, fill=RED, fg=WH, fs=64):
    if s < 0.05: return
    f = F(fs * s); b = d.textbbox((0, 0), txt, font=f); w = (b[2] - b[0]) + 70 * s; h = (b[3] - b[1]) + 46 * s
    d.rounded_rectangle((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), int(h / 2), fill=fill)
    d.text((cx - (b[2] + b[0]) / 2, cy - (b[3] + b[1]) / 2), txt, font=f, fill=fg)

def token_screen(k):
    def content(dd, Lr, pw, ph):
        cen(dd, "Aapka token", pw / 2, 200, F(48), GREY)
        sc = pop(k / 0.3); f = F(max(10, int(190 * sc)))
        b = dd.textbbox((0, 0), "#12", font=f); dd.text((pw / 2 - (b[2] + b[0]) / 2, 420 - (b[3] + b[1]) / 2), "#12", font=f, fill=INK)
        dd.rounded_rectangle((90, 580, pw - 90, 660), 40, fill=GREEN); cen(dd, "Confirmed", pw / 2, 590, F(44), WH)
        cen(dd, "No app download", pw / 2, 720, F(36, False), GREY)
    return content

def frame(t, T, G):
    img = Image.new('RGBA', (W, H), INK + (255,)); d = ImageDraw.Draw(img)
    s1, s2, s3, s4, s5, s6 = [a for a, b in T]
    if t < s2:  # HOOK: invite + long line, all on screen in frame 1
        stripes(d)
        ctext(d, "SHAADI SEASON", W / 2, 220, F(100), Y, 6)
        invite(img, W / 2, 560, 0.92 + 0.08 * pop(t / 0.3), -6 + 2 * math.sin(t * 3))
        bench(d, 7, cols=[WH] * 6 + [Y])
        badge(d, "Aage 9 log!", W / 2, 1270, 0.85 + 0.15 * pop(t / 0.35) + 0.03 * math.sin(t * 9))
    elif t < s3:  # PROBLEM: clock + 1 GHANTA + late ho jaunga
        stripes(d); k = t - s2; dur = s3 - s2
        ctext(d, "BENCH PE WAIT...", W / 2, 220, F(90), RED, 6, WH)
        L.clock(d, W / 2 - 290, 520, 130, k * 3)
        ctext(d, "1 GHANTA?", W / 2 + 140, 520, F(int(88 * min(1, pop(k / 0.3)))), WH, 5)
        bench(d, 7, cols=[WH] * 6 + [Y])
        if k > dur * 0.35:
            bubble(img, "Late ho jaunga!", 760, 830, pop((k - dur * 0.35) / 0.25) * 0.85, dark=False, fs=52)
        if k > dur * 0.6:
            invite(img, 300, 1290, 0.45 * pop((k - dur * 0.6) / 0.3), 10)
    elif t < s6:  # SOLUTION on yellow
        d = yellow(img)
        logo(img, 'i', 170, 140, 250)
        if t < s4:  # link -> token
            k = t - s3; dur = s4 - s3
            if k < dur * 0.45:
                ctext(d, "Ghar se token lo", W / 2 + 70, 250, F(66), INK)
                phone(img, W / 2, 880, 0.85 + 0.15 * pop(k / 0.3), browser(k, k > dur * 0.25))
            else:
                kk = k - dur * 0.45
                ctext(d, "Link ya QR", W / 2 + 70, 250, F(70), INK)
                phone(img, W / 2 - 110, 880, 0.95, token_screen(kk))
                ps = pop(kk / 0.3)
                if ps > 0.05:
                    sz = int(260 * ps)
                    d.rounded_rectangle((850 - sz / 2 - 20, 1160 - sz / 2 - 20, 850 + sz / 2 + 20, 1160 + sz / 2 + 20), 24, fill=WH, outline=INK, width=8)
                    if ps > 0.9: L.draw_qr(d, 850 - 130, 1160 - 130, 260)
        elif t < s5:  # live counter + chai
            k = t - s4; dur = s5 - s4
            seg = dur * 0.6 / 2; n = 3 if k < seg else 2
            ctext(d, "LIVE: aage kitne log", W / 2 + 70, 250, F(62), INK)
            phone(img, 400, 820, 0.85, counter(min(n, 3) if k < dur * 0.6 else 2, k, seg, "Token #12"))
            if k > dur * 0.45:
                kk = k - dur * 0.45; s_ = min(1, pop(kk / 0.3))
                chai(d, 840, 860)
                ctext(d, "Tab tak", 840, 1010, F(int(56 * s_)), INK)
                ctext(d, "ready ho jao", 840, 1075, F(int(56 * s_)), INK)
        else:  # aage 1 -> chair
            k = t - s5; dur = s6 - s5
            if k < dur * 0.5:
                ctext(d, "Aage 1 bacha?", W / 2 + 70, 250, F(70), INK)
                phone(img, W / 2, 810, 0.92, counter(1, k, dur * 0.5, "Token #12"))
                badge(d, "Ab niklo!", W / 2, 1310, pop((k - 0.25) / 0.3) if k > 0.25 else 0, fill=GREEN)
            else:
                kk = k - dur * 0.5
                ctext(d, "Seedha kursi pe", W / 2 + 70, 250, F(70), INK)
                chair(d, W / 2, 950, 1.6 * max(0.05, min(1, pop(kk / 0.3))))
                if kk > 0.2: person(d, W / 2, 760, 1.9 * max(0.05, min(1, pop((kk - 0.2) / 0.3))), (230, 230, 235))
                badge(d, "0 min wait", W / 2, 1260, pop((kk - 0.3) / 0.3) if kk > 0.3 else 0, fill=INK, fg=Y, fs=60)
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
        for tt in [0.0, 1.5, 3.0, 5.0, 6.2, 7.8, 9.0, 10.8, 12.0, 13.4, 14.2, 17.0]:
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
