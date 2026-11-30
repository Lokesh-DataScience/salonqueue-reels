"""2026-11-30 reel (customer, for 1 Dec 8 PM): 'Salon ki line... bina app download kiye skip karo!'
NO APP stamp on an install screen -> bench 1 ghanta -> browser link 'Token lo' + wall QR -> Token #17, live aage 3/2 -> aage 1, ab niklo, kursi -> link in bio + 'salon list pe nahi? tag karo'.
Reuses helpers from r2026-11-26-1600.py and r2026-11-28-2000.py.
Usage: python3 r2026-11-30-2000.py frames OUTDIR [timing.json] | python3 r2026-11-30-2000.py render out.mp4 [timing.json]
"""
import sys, json, math, subprocess, importlib.util, os
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('lib', f'{HERE}/r2026-11-26-1600.py'); L = importlib.util.module_from_spec(spec); spec.loader.exec_module(L)
spec2 = importlib.util.spec_from_file_location('lib2', f'{HERE}/r2026-11-28-2000.py'); L2 = importlib.util.module_from_spec(spec2); spec2.loader.exec_module(L2)
W, H, FPS, Y, INK, WH, GREY, F = L.W, L.H, L.FPS, L.Y, L.INK, L.WH, L.GREY, L.F
ease, pop, ctext, logo, phone, bubble, person, captions = L.ease, L.pop, L.ctext, L.logo, L.phone, L.bubble, L.person, L.captions
stripes, yellow, chair = L2.stripes, L2.yellow, L2.chair
RED = (226, 64, 64); GREEN = (40, 160, 80); LG = (225, 228, 235)

LINES = [
    "Salon ki line...|bina app download kiye|skip karo!",
    "Warna bench pe|ek ghanta...|\"kitne log|aage hain?\"",
    "No app.|Bas link kholo...|ya salon ka|QR scan karo.",
    "Token mil gaya!|Phone pe live dekho,|aage kitne log.",
    "Aage ek bacha?|Ab niklo...|seedha kursi pe.",
    "Token link|bio mein!|Aapka salon|list pe nahi?|Unhe tag karo!",
]
DEFAULT_T = [[0.0, 2.3], [2.3, 5.3], [5.3, 8.2], [8.2, 11.0], [11.0, 13.4], [13.4, 17.6]]

def groups(T):
    out = []
    for li, (line, (a, b)) in enumerate(zip(LINES, T)):
        gs = line.split('|'); tot = sum(len(g) + 3 for g in gs); t = a
        for g in gs:
            dt = (b - a) * (len(g) + 3) / tot; out.append((t, t + dt, g, li)); t += dt
    return out

def tw(dd, txt, f):
    b = dd.textbbox((0, 0), txt, font=f); return b

def cen(dd, txt, cx, y, f, col):
    b = dd.textbbox((0, 0), txt, font=f); dd.text((cx - (b[2] + b[0]) / 2, y), txt, font=f, fill=col)

def stamp(img, txt, cx, cy, s, ang=-12):
    def fn(d, Lr):
        d.rounded_rectangle((20, 20, 740, 300), 40, outline=RED, width=22)
        f = F(170); b = d.textbbox((0, 0), txt, font=f)
        d.text((380 - (b[2] + b[0]) / 2, 160 - (b[3] + b[1]) / 2), txt, font=f, fill=RED)
    r = L.scaled_layer(fn, s, cx, cy, (760, 320))
    if r:
        lay, pos = r
        lay = lay.rotate(ang, resample=Image.BICUBIC, expand=True)
        img.alpha_composite(lay, (int(cx - lay.width / 2), int(cy - lay.height / 2)))

def install_screen(t):
    def content(dd, Lr, pw, ph):
        dd.rounded_rectangle((60, 130, 200, 270), 34, fill=LG)
        for i in range(3): dd.rounded_rectangle((225, 150 + i * 42, 225 + (180 - i * 40), 172 + i * 42), 10, fill=LG)
        dd.rounded_rectangle((60, 330, pw - 60, 440), 40, fill=(60, 120, 230))
        cen(dd, "INSTALL", pw / 2, 345, F(56), WH)
        # stuck progress bar
        p = min(0.93, 0.2 + t * 0.6)
        dd.rounded_rectangle((60, 490, pw - 60, 520), 15, fill=LG)
        dd.rounded_rectangle((60, 490, 60 + (pw - 120) * p, 520), 15, fill=(60, 120, 230))
        cen(dd, "Storage full!", pw / 2, 550, F(48), RED)
        cen(dd, "Downloading...", pw / 2, 640, F(40, False), GREY)
        cen(dd, "ek aur app?", pw / 2, 700, F(40, False), GREY)
    return content

def browser(k, tapped):
    def content(dd, Lr, pw, ph):
        dd.rounded_rectangle((44, 110, pw - 44, 180), 30, fill=LG)
        dd.text((72, 128), "salonqueue.onrender.com/c", font=F(25, False), fill=INK)
        cen(dd, "Salon Queue", pw / 2, 230, F(52), INK)
        cen(dd, "No app download", pw / 2, 310, F(36, False), GREY)
        sc = 0.94 if tapped else 1.0
        bw, bh = (pw - 140) * sc, 140 * sc
        dd.rounded_rectangle((pw / 2 - bw / 2, 470 - bh / 2, pw / 2 + bw / 2, 470 + bh / 2), 50, fill=Y)
        f = F(int(66 * sc)); b = dd.textbbox((0, 0), "TOKEN LO", font=f)
        dd.text((pw / 2 - (b[2] + b[0]) / 2, 470 - (b[3] + b[1]) / 2), "TOKEN LO", font=f, fill=INK)
        if tapped:
            rr = 40 + (k * 300) % 120
            dd.ellipse((pw / 2 - rr, 470 - rr, pw / 2 + rr, 470 + rr), outline=INK, width=6)
        cen(dd, "aage kitne log? LIVE", pw / 2, 600, F(36, False), GREY)
    return content

def counter(n, k, seg, token="Token #17"):
    def content(dd, Lr, pw, ph):
        dd.ellipse((70, 140, 96, 166), fill=RED); dd.text((108, 130), "LIVE", font=F(38), fill=RED)
        b = dd.textbbox((0, 0), token, font=F(40)); dd.text((pw - 70 - b[2], 130), token, font=F(40), fill=INK)
        cen(dd, "aage", pw / 2, 250, F(56), GREY)
        sc = pop((k % seg) / seg / 0.25) if seg else 1
        f = F(max(10, int(300 * sc))); b = dd.textbbox((0, 0), str(n), font=f)
        dd.text((pw / 2 - (b[2] + b[0]) / 2, 470 - (b[3] + b[1]) / 2), str(n), font=f, fill=INK if n > 1 else GREEN)
        cen(dd, "log", pw / 2, 620, F(56), GREY)
        for i in range(4):
            cx_ = pw / 2 - 120 + i * 80; dd.ellipse((cx_ - 26, 740, cx_ + 26, 792), fill=Y if i < n else LG)
    return content

def frame(t, T, G):
    img = Image.new('RGBA', (W, H), INK + (255,)); d = ImageDraw.Draw(img)
    s1, s2, s3, s4, s5, s6 = [a for a, b in T]
    if t < s2:  # HOOK: install screen + NO APP stamp
        stripes(d)
        ctext(d, "SALON KI LINE?", W / 2, 230, F(100), Y, 6)
        ctext(d, "bina app ke skip karo", W / 2, 345, F(60), WH)
        phone(img, W / 2, 840, 0.95, install_screen(t))
        st = 0.55
        if t > st:
            stamp(img, "NO APP", W / 2, 820, 1.25 - 0.25 * ease((t - st) / 0.22))
    elif t < s3:  # PROBLEM: bench, 1 ghanta
        stripes(d); k = t - s2; dur = s3 - s2
        ctext(d, "WARNA...", W / 2, 230, F(100), Y, 6)
        L.clock(d, W / 2, 510, 150, k)
        # bench with people
        d.rounded_rectangle((110, 1010, 970, 1050), 16, fill=(120, 90, 60))
        for x in (170, 930): d.rectangle((x - 14, 1050, x + 14, 1150), fill=(120, 90, 60))
        for i in range(6):
            if k > i * 0.1:
                person(d, 180 + i * 144, 970 - 30 * (1 - ease((k - i * 0.1) / 0.2)), 1.25, WH if i < 5 else Y)
        if k > 0.6:
            ctext(d, "1 GHANTA", W / 2, 760, F(int(110 * min(1, pop((k - 0.6) / 0.3)))), RED, 6, WH)
        if k > dur * 0.5:
            bubble(img, "\"Kitne log aage hain?\"", W / 2, 1260, pop((k - dur * 0.5) / 0.3), dark=False, fs=54)
    elif t < s6:  # SOLUTION on yellow
        d = yellow(img)
        logo(img, 'i', 170, 140, 250)
        if t < s4:  # link or QR
            k = t - s3; dur = s4 - s3
            if k < dur * 0.55:
                ctext(d, "Bas link kholo", W / 2 + 70, 250, F(72), INK)
                phone(img, W / 2, 880, 0.8 + 0.2 * pop(k / 0.35), browser(k, k > dur * 0.3))
            else:
                kk = k - dur * 0.55
                ctext(d, "ya QR scan karo", W / 2 + 70, 250, F(72), INK)
                ps = max(0.05, pop(kk / 0.3))
                d.rounded_rectangle((W / 2 - 300 * ps, 820 - 380 * ps, W / 2 + 300 * ps, 820 + 380 * ps), int(40 * ps) + 1, fill=WH, outline=INK, width=10)
                if ps > 0.9:
                    ctext(d, "Salon ki wall pe", W / 2, 520, F(44), INK)
                    L.draw_qr(d, W / 2 - 200, 600, 400)
                    logo(img, 'i', 120, W / 2, 1110)
                    yy = 600 + (kk * 520) % 400
                    d.rectangle((W / 2 - 230, yy, W / 2 + 230, yy + 10), fill=RED)
        elif t < s5:  # token + live counter
            k = t - s4; dur = s5 - s4
            if k < dur * 0.3:
                ctext(d, "Token mil gaya!", W / 2 + 70, 250, F(72), INK)
                def content(dd, Lr, pw, ph):
                    cen(dd, "Aapka token", pw / 2, 200, F(48), GREY)
                    sc = pop(k / 0.3); f = F(max(10, int(190 * sc)))
                    b = dd.textbbox((0, 0), "#17", font=f); dd.text((pw / 2 - (b[2] + b[0]) / 2, 420 - (b[3] + b[1]) / 2), "#17", font=f, fill=INK)
                    dd.rounded_rectangle((90, 580, pw - 90, 660), 40, fill=GREEN); cen(dd, "Confirmed", pw / 2, 590, F(44), WH)
                phone(img, W / 2, 870, 1.0, content)
            else:
                kk = k - dur * 0.3; seg = (dur * 0.7) / 2
                n = 3 if kk < seg else 2
                ctext(d, "LIVE: aage kitne log", W / 2 + 70, 250, F(62), INK)
                phone(img, W / 2, 870, 1.0, counter(n, kk, seg))
                chai_x = 870
                L2.chai(d, chai_x, 1290)
        else:  # aage 1 -> ab niklo -> kursi
            k = t - s5; dur = s6 - s5
            if k < dur * 0.55:
                ctext(d, "Aage sirf 1!", W / 2 + 70, 250, F(76), INK)
                phone(img, W / 2, 870, 1.0, counter(1, k, dur * 0.55))
                if k > dur * 0.25:
                    bubble(img, "Ab niklo!", W / 2, 1320, pop((k - dur * 0.25) / 0.3), dark=True, fs=62)
            else:
                kk = k - dur * 0.55
                ctext(d, "Seedha kursi pe", W / 2 + 70, 250, F(72), INK)
                chair(d, W / 2, 900, 2.2 * pop(kk / 0.35))
                if kk > 0.3:
                    person(d, W / 2, 700 + 40 * (1 - ease((kk - 0.3) / 0.3)), 2.4, WH)
                    ctext(d, "0 min wait", W / 2, 1290, F(int(90 * min(1, pop((kk - 0.3) / 0.3)))), INK, 0)
    else:  # CTA
        k = t - s6
        stripes(d)
        logo(img, 'y', max(1, int(330 * pop(k / 0.4))), W / 2, 380)
        ctext(d, "Salon Queue", W / 2, 600, F(64), WH)
        if k > 0.3:
            ps = pop((k - .3) / .35); bw, bh = 860 * ps, 180 * ps
            d.rounded_rectangle((W / 2 - bw / 2, 790 - bh / 2, W / 2 + bw / 2, 790 + bh / 2), int(60 * ps) + 1, fill=Y)
            ctext(d, "Token link bio mein", W / 2, 790, F(max(10, int(72 * ps))), INK)
            # up arrow
            if ps > 0.9:
                ay = 660 - 14 * abs(math.sin(k * 5))
                d.polygon([(W / 2 + 470, ay - 40), (W / 2 + 430, ay + 20), (W / 2 + 510, ay + 20)], fill=Y)
        if k > 1.4:
            sc = min(1, pop((k - 1.4) / .3))
            ctext(d, "Aapka salon list pe nahi?", W / 2, 990, F(int(60 * sc)), WH)
        if k > 2.0:
            sc = min(1, pop((k - 2.0) / .3))
            ctext(d, "Unhe tag karo!", W / 2, 1100, F(int(84 * sc)), Y)
        if k > 2.6:
            ctext(d, "@salonqueueapp", W / 2, 1210, F(46, False), WH)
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
        for tt in [0.0, 1.2, 3.0, 4.6, 6.0, 7.6, 8.6, 10.2, 11.6, 13.0, 14.0, 16.8]:
            frame(tt, T, G).save(f'{sys.argv[2]}/f_{tt:05.2f}.png')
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
