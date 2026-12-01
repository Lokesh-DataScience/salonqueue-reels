"""2026-12-01 8 PM owner reel: 'Salon owner ho? Bas ek word bhejo... JOIN!'
DM screen sending JOIN -> shaam ka rush bench + 'kitna time?' -> JOIN sent + QR on wall -> customer scans, token, ghar se bhi -> live aage 3/2 + bench pe bheed kam -> logo + DM JOIN kisi bhi shehar se.
Reuses helpers from r2026-11-26-1600.py, r2026-11-28-2000.py, r2026-11-30-2000.py.
Usage: python3 r2026-12-01-2000.py frames OUTDIR [timing.json] | python3 r2026-12-01-2000.py render out.mp4 [timing.json]
"""
import sys, json, math, subprocess, importlib.util, os
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__))
def _load(name, fn):
    s = importlib.util.spec_from_file_location(name, f'{HERE}/{fn}'); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
L = _load('lib', 'r2026-11-26-1600.py'); L2 = _load('lib2', 'r2026-11-28-2000.py'); L3 = _load('lib3', 'r2026-11-30-2000.py')
W, H, FPS, Y, INK, WH, GREY, F = L.W, L.H, L.FPS, L.Y, L.INK, L.WH, L.GREY, L.F
ease, pop, ctext, logo, phone, bubble, person, captions = L.ease, L.pop, L.ctext, L.logo, L.phone, L.bubble, L.person, L.captions
stripes, yellow = L2.stripes, L2.yellow
cen, counter = L3.cen, L3.counter
RED = (226, 64, 64); GREEN = (40, 160, 80); LG = (225, 228, 235); BLUE = (60, 120, 230)

LINES = [
    "Salon owner ho?|Bas ek word bhejo...|JOIN!",
    "Warna shaam ko|bench full...|aur sabka sawaal,|\"kitna time?\"",
    "DM karo JOIN...|phir QR salon ki|wall pe lagao.",
    "Customer scan kare,|token le...|ghar se bhi.",
    "Phone pe live dekhe,|aage kitne log.|Bench pe bheed kam!",
    "Kisi bhi|shehar se...|DM karo JOIN!",
]
DEFAULT_T = [[0.0, 2.4], [2.4, 5.6], [5.6, 8.4], [8.4, 11.0], [11.0, 13.8], [13.8, 17.4]]

def groups(T):
    out = []
    for li, (line, (a, b)) in enumerate(zip(LINES, T)):
        gs = line.split('|'); tot = sum(len(g) + 3 for g in gs); t = a
        for g in gs:
            dt = (b - a) * (len(g) + 3) / tot; out.append((t, t + dt, g, li)); t += dt
    return out

def dm_screen(k, typed, sent, ticks=False):
    """Instagram-style DM chat with @salonqueueapp; typed = chars of JOIN in input box; sent = scale of sent bubble"""
    def content(dd, Lr, pw, ph):
        dd.line([(40, 200), (pw - 40, 200)], fill=LG, width=3)
        dd.ellipse((60, 110, 136, 186), fill=INK)
        lg = L.LOGO_Y.resize((56, 56)); Lr.alpha_composite(lg, (70, 120))
        dd.text((156, 115), "salonqueueapp", font=F(36), fill=INK)
        dd.text((156, 158), "Salon Queue", font=F(26, False), fill=GREY)
        # input box
        dd.rounded_rectangle((50, ph - 170, pw - 50, ph - 80), 45, outline=LG, width=4, fill=WH)
        if typed:
            dd.text((90, ph - 150), "JOIN"[:typed], font=F(44), fill=INK)
        else:
            dd.text((90, ph - 146), "Message...", font=F(36, False), fill=GREY)
        dd.text((pw - 160, ph - 146), "Send", font=F(36), fill=BLUE)
        if sent > 0.02:
            s = sent; bw, bh = 240 * s, 110 * s
            x1, y1 = pw - 60, 560
            dd.rounded_rectangle((x1 - bw, y1 - bh, x1, y1), int(50 * s) + 1, fill=Y)
            f = F(max(10, int(64 * s))); b = dd.textbbox((0, 0), "JOIN", font=f)
            dd.text((x1 - bw / 2 - (b[2] + b[0]) / 2, y1 - bh / 2 - (b[3] + b[1]) / 2), "JOIN", font=f, fill=INK)
            if ticks and s > 0.95:
                dd.text((x1 - 110, y1 + 12), "Sent", font=F(30, False), fill=GREY)
    return content

def bench(d, n, y=1010, cols=None):
    d.rounded_rectangle((110, y, 970, y + 40), 16, fill=(120, 90, 60))
    for x in (170, 930): d.rectangle((x - 14, y + 40, x + 14, y + 140), fill=(120, 90, 60))
    for i in range(n):
        person(d, 180 + i * 144, y - 40, 1.25, (cols or [WH] * 6)[i])

def house(d, cx, cy, s, col=INK):
    d.polygon([(cx - 110 * s, cy - 10 * s), (cx, cy - 110 * s), (cx + 110 * s, cy - 10 * s)], fill=col)
    d.rectangle((cx - 80 * s, cy - 10 * s, cx + 80 * s, cy + 100 * s), fill=col)
    d.rectangle((cx - 25 * s, cy + 30 * s, cx + 25 * s, cy + 100 * s), fill=Y)

def frame(t, T, G):
    img = Image.new('RGBA', (W, H), INK + (255,)); d = ImageDraw.Draw(img)
    s1, s2, s3, s4, s5, s6 = [a for a, b in T]
    if t < s2:  # HOOK: DM screen, JOIN typed + sent
        stripes(d)
        ctext(d, "SALON OWNER HO?", W / 2, 230, F(96), Y, 6)
        ctext(d, "Bas 1 word bhejo", W / 2, 345, F(62), WH)
        typed = min(4, int(t / 0.12) + 1)
        sent = pop((t - 0.75) / 0.3) if t > 0.75 else 0
        phone(img, W / 2, 850, 0.95, dm_screen(t, 0 if sent else typed, sent, True))
    elif t < s3:  # PROBLEM: shaam ka rush
        stripes(d); k = t - s2; dur = s3 - s2
        ctext(d, "SHAAM KA RUSH", W / 2, 230, F(96), RED, 6, WH)
        L.clock(d, W / 2, 520, 150, k)
        n = min(6, 1 + int(k / 0.12))
        bench(d, n, cols=[WH] * 5 + [Y])
        qs = [("Kitna time?", 300, 760), ("Mera kab?", 800, 690), ("Kitne log?", 780, 1240), ("Kitna time??", 320, 1270)]
        for i, (q, x, y) in enumerate(qs):
            st = dur * 0.35 + i * 0.2
            if k > st: bubble(img, q, x, y, pop((k - st) / 0.25) * 0.85, dark=(i % 2 == 1), fs=50)
    elif t < s6:  # SOLUTION on yellow
        d = yellow(img)
        logo(img, 'i', 170, 140, 250)
        if t < s4:  # JOIN sent -> QR on wall
            k = t - s3; dur = s4 - s3
            if k < dur * 0.45:
                ctext(d, "1. DM karo JOIN", W / 2 + 70, 250, F(70), INK)
                phone(img, W / 2, 880, 0.8 + 0.2 * pop(k / 0.35), dm_screen(k, 0, 1.0, True))
            else:
                kk = k - dur * 0.45
                ctext(d, "2. QR wall pe lagao", W / 2 + 70, 250, F(64), INK)
                ps = max(0.05, pop(kk / 0.3))
                d.rounded_rectangle((W / 2 - 300 * ps, 820 - 380 * ps, W / 2 + 300 * ps, 820 + 380 * ps), int(40 * ps) + 1, fill=WH, outline=INK, width=10)
                if ps > 0.9:
                    ctext(d, "Token lo, scan karo", W / 2, 520, F(44), INK)
                    L.draw_qr(d, W / 2 - 200, 600, 400)
                    logo(img, 'i', 120, W / 2, 1110)
                    # tape corners
                    for x in (W / 2 - 300, W / 2 + 300):
                        d.polygon([(x - 50, 440), (x + 50, 440), (x + 40, 480), (x - 60, 480)], fill=(240, 235, 210))
        elif t < s5:  # customer scans, token, ghar se bhi
            k = t - s4; dur = s5 - s4
            ctext(d, "Customer: token lo", W / 2 + 70, 250, F(64), INK)
            def content(dd, Lr, pw, ph):
                cen(dd, "Aapka token", pw / 2, 200, F(48), GREY)
                sc = pop(k / 0.3); f = F(max(10, int(190 * sc)))
                b = dd.textbbox((0, 0), "#23", font=f); dd.text((pw / 2 - (b[2] + b[0]) / 2, 420 - (b[3] + b[1]) / 2), "#23", font=f, fill=INK)
                dd.rounded_rectangle((90, 580, pw - 90, 660), 40, fill=GREEN); cen(dd, "Confirmed", pw / 2, 590, F(44), WH)
            phone(img, W / 2, 860, 1.0, content)
            if k > dur * 0.55:
                kk = k - dur * 0.55
                house(d, 870, 1300, 0.9 * min(1, pop(kk / 0.3)))
                bubble(img, "Ghar se bhi!", 400, 1310, pop(kk / 0.3), dark=True, fs=56)
        else:  # live counter + bench pe bheed kam
            k = t - s5; dur = s6 - s5
            if k < dur * 0.55:
                seg = dur * 0.55 / 2; n = 3 if k < seg else 2
                ctext(d, "LIVE: aage kitne log", W / 2 + 70, 250, F(62), INK)
                phone(img, W / 2, 870, 1.0, counter(n, k, seg, "Token #23"))
            else:
                kk = k - dur * 0.55
                ctext(d, "Bench pe bheed kam", W / 2 + 70, 250, F(66), INK)
                d.rounded_rectangle((110, 1010, 970, 1050), 16, fill=(120, 90, 60))
                for x in (170, 930): d.rectangle((x - 14, 1050, x + 14, 1150), fill=(120, 90, 60))
                # people leave: 6 -> 2
                left = 6 - min(4, int(kk / 0.15))
                for i in range(left): person(d, 180 + i * 144, 970, 1.25, INK)
                ctext(d, "Aap bas kaanchi chalao", W / 2, 700, F(int(66 * min(1, pop(kk / 0.3)))), INK)
    else:  # CTA
        k = t - s6
        stripes(d)
        logo(img, 'y', max(1, int(330 * pop(k / 0.4))), W / 2, 380)
        ctext(d, "Salon owner ho?", W / 2, 620, F(76), WH)
        if k > 0.3:
            ps = pop((k - .3) / .35); bw, bh = 820 * ps, 190 * ps
            d.rounded_rectangle((W / 2 - bw / 2, 820 - bh / 2, W / 2 + bw / 2, 820 + bh / 2), int(60 * ps) + 1, fill=Y)
            ctext(d, "DM \"JOIN\"", W / 2, 820, F(max(10, int(100 * ps))), INK)
        if k > 1.0:
            ctext(d, "Kisi bhi shehar se", W / 2, 1020, F(int(70 * min(1, pop((k - 1.0) / .3)))), Y)
        if k > 1.8:
            ctext(d, "@salonqueueapp", W / 2, 1130, F(48, False), WH)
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
        for tt in [0.0, 0.5, 1.5, 3.0, 5.0, 6.2, 7.8, 9.0, 10.5, 12.0, 13.4, 16.8]:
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
