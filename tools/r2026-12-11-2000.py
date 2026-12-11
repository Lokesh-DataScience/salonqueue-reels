"""2026-12-11 8 PM owner reel: 'Do salon... ek hi shaam. Farak dekho!'
Split screen BINA QR (dark, crowded bench) vs QR WALA (yellow, calm) -> left side: bubble flood + clock ->
right side: wall QR + customer scans -> token -> LIVE aage 4..1 from home -> split again, right side calm + barber
scissors + 'Bheed kam' -> CTA logo + DM karo JOIN + kisi bhi shehar se.
Usage: python3 r2026-12-11-2000.py frames OUTDIR [timing.json] | python3 r2026-12-11-2000.py render out.mp4 [timing.json]
"""
import sys, json, math, subprocess, importlib.util, os
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__))
def _load(name, fn):
    s = importlib.util.spec_from_file_location(name, f'{HERE}/{fn}'); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
L = _load('lib', 'r2026-11-26-1600.py'); L2 = _load('lib2', 'r2026-11-28-2000.py'); L3 = _load('lib3', 'r2026-11-30-2000.py')
L4 = _load('lib4', 'r2026-12-02-2000.py'); L5 = _load('lib5', 'r2026-12-04-2000.py'); L7 = _load('lib7', 'r2026-12-03-2000.py')
L8 = _load('lib8', 'r2026-12-08-2000.py'); L1 = _load('lib1', 'r2026-12-01-2000.py')
W, H, FPS, Y, INK, WH, GREY, F = L.W, L.H, L.FPS, L.Y, L.INK, L.WH, L.GREY, L.F
pop, ctext, logo, phone, bubble, person, captions, clock = L.pop, L.ctext, L.logo, L.phone, L.bubble, L.person, L.captions, L.clock
stripes, yellow, chair = L2.stripes, L2.yellow, L2.chair
cen, counter = L3.cen, L3.counter
badge = L4.badge
salon_icon = L5.salon_icon
wall_poster = L7.wall_poster
scissors = L8.scissors
house, dm_screen = L1.house, L1.dm_screen
RED = (226, 64, 64); GREEN = (40, 160, 80); DARK2 = (44, 49, 64); WOOD = (120, 90, 60)

LINES = [
    "Do salon...|ek hi shaam.|Farak dekho!",
    "Yahan...|har do minute:|kitne log aage hain?",
    "Aur yahan?|Wall pe bas ek QR...|customer token leta hai.",
    "Ghar se hi,|phone pe live dekhta hai...|aage kitne log.",
    "Bench pe bheed kam...|aur barber bas kaam pe!",
    "Salon owner ho?|Kisi bhi shehar se...|DM karo JOIN!",
]
DEFAULT_T = [[0.0, 2.4], [2.4, 5.2], [5.2, 8.4], [8.4, 11.4], [11.4, 13.8], [13.8, 17.6]]

def groups(T):
    out = []
    for li, (line, (a, b)) in enumerate(zip(LINES, T)):
        gs = line.split('|'); tot = sum(len(g) + 3 for g in gs); t = a
        for g in gs:
            dt = (b - a) * (len(g) + 3) / tot; out.append((t, t + dt, g, li)); t += dt
    return out

def mini_bench(d, cx, y, n, s, col=WH, wood=WOOD, t=0, jitter=False):
    w = 440 * s
    d.rounded_rectangle((cx - w / 2, y, cx + w / 2, y + 22 * s), int(9 * s), fill=wood)
    for x in (cx - w / 2 + 30 * s, cx + w / 2 - 30 * s): d.rectangle((x - 8 * s, y + 22 * s, x + 8 * s, y + 80 * s), fill=wood)
    gap = (w - 60 * s) / max(1, 5)
    for i in range(n):
        jx = math.sin(t * 30 + i * 2) * 4 if jitter else 0
        person(d, cx - w / 2 + 30 * s + gap * i + jx + (gap * 0.5 if n < 6 else 0), y - 22 * s, 0.85 * s, col)

def split_bg(img, d, prog=1.0):
    """left dark, right yellow, prog = how far the split has opened (0..1)"""
    d.rectangle((0, 0, W // 2, H), fill=DARK2)
    for i in range(0, W // 2, 90): d.rectangle((i, 0, i + 45, H), fill=(50, 55, 71))
    right = Image.new('RGBA', (W, H)); yellow(right)
    img.paste(right.crop((W // 2, 0, W, H)), (W // 2, 0))
    d.rectangle((W // 2 - 6, 0, W // 2 + 6, H), fill=WH)

def vs(d, cx, cy, s):
    if s < 0.05: return
    r = 78 * s
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=RED, outline=WH, width=int(8 * s) + 1)
    ctext(d, "VS", cx, cy, F(70 * s), WH)

def check(d, cx, cy, r, s):
    if s < 0.05: return
    r *= s
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=GREEN, outline=WH, width=8)
    d.line([(cx - r * .45, cy), (cx - r * .1, cy + r * .38), (cx + r * .5, cy - r * .35)], fill=WH, width=int(r * .18), joint='curve')

def cross(d, cx, cy, r, s):
    if s < 0.05: return
    r *= s
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=RED, outline=WH, width=8)
    for a, b in (((-1, -1), (1, 1)), ((-1, 1), (1, -1))):
        d.line([(cx + a[0] * r * .4, cy + a[1] * r * .4), (cx + b[0] * r * .4, cy + b[1] * r * .4)], fill=WH, width=int(r * .18))

def scan_screen(k):
    def content(dd, Lr, pw, ph):
        cen(dd, "Scan ho gaya!", pw / 2, 150, F(44), GREEN)
        cen(dd, "Aapka token", pw / 2, 240, F(46), GREY)
        sc = pop(k / 0.3); f = F(max(10, int(190 * sc)))
        b = dd.textbbox((0, 0), "#9", font=f); dd.text((pw / 2 - (b[2] + b[0]) / 2, 450 - (b[3] + b[1]) / 2), "#9", font=f, fill=INK)
        dd.rounded_rectangle((90, 610, pw - 90, 690), 40, fill=GREEN); cen(dd, "Confirmed", pw / 2, 620, F(44), WH)
        cen(dd, "No app download", pw / 2, 750, F(34, False), GREY)
    return content

BUBS = [("Kitne log aage?", 280, 620, 0.00), ("Kitna time?", 790, 760, 0.30), ("Mera kab?", 260, 800, 0.55),
        ("Kitne log aage hain??", 560, 960, 0.85), ("Bas 5 minute?", 800, 600, 1.15), ("Aur kitni der?", 250, 470, 1.45)]

def frame(t, T, G):
    img = Image.new('RGBA', (W, H), INK + (255,)); d = ImageDraw.Draw(img)
    s1, s2, s3, s4, s5, s6 = [a for a, b in T]
    if t < s2:  # HOOK: split screen in frame 1
        split_bg(img, d)
        ctext(d, "DO SALON...", W / 2, 215, F(104), WH, 8, INK)
        ctext(d, "EK HI SHAAM", W / 2, 330, F(76), Y, 7, INK)
        badge(d, "BINA QR", W / 4, 470, 1.0, fill=RED)
        badge(d, "QR WALA", 3 * W / 4, 470, 1.0, fill=INK, fg=Y)
        salon_icon(d, W / 4, 700, 0.8); salon_icon(d, 3 * W / 4, 700, 0.8)
        # left: crowded, jittering; right: calm, 1 person + QR poster
        mini_bench(d, W / 4, 1080, 6, 1.0, WH, t=t, jitter=True)
        for j in range(3): person(d, 70 + j * 75, 960 + (j % 2) * 10 + math.sin(t * 25 + j) * 4, 0.8, (200, 205, 215))
        mini_bench(d, 3 * W / 4, 1080, 1, 1.0, INK, wood=INK)
        wall_poster(d, 3 * W / 4 + 130, 900, 0.36)
        vs(d, W / 2, 700, 0.85 + 0.15 * pop(t / 0.3) + 0.04 * math.sin(t * 8))
        if t - s1 > 1.3:
            badge(d, "Farak dekho!", W / 2, 1270, pop((t - s1 - 1.3) / 0.3) * (1 + 0.03 * math.sin(t * 10)), fill=WH, fg=INK, fs=66)
    elif t < s3:  # PROBLEM: left side full screen, bubble flood
        stripes(d); k = t - s2; dur = s3 - s2
        badge(d, "BINA QR", W / 2, 210, 1.0, fill=RED)
        clock(d, W / 2, 400, 110, t)
        L4.bench(d, 7, y=1180)
        for txt, x, y, at in BUBS:
            at2 = at * dur / 1.8
            if k > at2:
                bubble(img, txt, x, y, pop((k - at2) / 0.25) * 0.82 + 0.02 * math.sin(t * 9 + x), fs=48)
        cross(d, 930, 400, 70, pop((k - dur * 0.6) / 0.3) if k > dur * 0.6 else 0)
    elif t < s5:  # SOLUTION on yellow (right side)
        d = yellow(img)
        badge(d, "QR WALA", W / 2, 210, 1.0, fill=INK, fg=Y)
        logo(img, 'i', 150, 120, 210)
        if t < s4:  # wall QR + scan -> token
            k = t - s3; dur = s4 - s3
            wall_poster(d, 300, 820, 0.95 * max(0.05, min(1, pop(k / 0.35))))
            if k > 0.5:
                ps = min(1, pop((k - 0.5) / 0.3))
                if k < dur * 0.55:
                    def scanning(dd, Lr, pw, ph, kk=k):
                        dd.rectangle((40, 30, pw - 40, ph - 40), fill=INK)
                        cen(dd, "Scan QR", pw / 2, 120, F(44), WH)
                        x0, y0, sz = 110, 280, pw - 220
                        for (a, b) in [((x0, y0), (x0 + 60, y0)), ((x0, y0), (x0, y0 + 60)), ((x0 + sz, y0), (x0 + sz - 60, y0)), ((x0 + sz, y0), (x0 + sz, y0 + 60)),
                                       ((x0, y0 + sz), (x0 + 60, y0 + sz)), ((x0, y0 + sz), (x0, y0 + sz - 60)), ((x0 + sz, y0 + sz), (x0 + sz - 60, y0 + sz)), ((x0 + sz, y0 + sz), (x0 + sz, y0 + sz - 60))]:
                            dd.line([a, b], fill=Y, width=10)
                        L.draw_qr(dd, x0 + 30, y0 + 30, sz - 60, WH)
                        ly = y0 + (math.sin(kk * 5) * 0.5 + 0.5) * sz
                        dd.line([(x0, ly), (x0 + sz, ly)], fill=RED, width=8)
                    phone(img, 790, 900, 0.7 * ps, scanning)
                else:
                    phone(img, 790, 900, 0.7, scan_screen(k - dur * 0.55))
        else:  # live counter from home
            k = t - s4; dur = s5 - s4
            seg = dur / 4; n = max(1, 4 - int(k / seg))
            ctext(d, "Ghar se hi: LIVE", W / 2, 360, F(70), INK)
            house(d, 260, 1010, 1.6 * max(0.05, min(1, pop(k / 0.3))))
            person(d, 260, 1110, 1.3, WH)
            phone(img, 760, 900, 0.68, counter(n, k, seg, "Token #9"))
    elif t < s6:  # back to split: left chaos, right calm + barber working
        k = t - s5; dur = s6 - s5
        split_bg(img, d)
        badge(d, "BINA QR", W / 4, 250, 1.0, fill=RED)
        badge(d, "QR WALA", 3 * W / 4, 250, 1.0, fill=INK, fg=Y)
        mini_bench(d, W / 4, 1080, 6, 1.0, WH, t=t, jitter=True)
        for j in range(3): person(d, 70 + j * 75, 960 + (j % 2) * 10 + math.sin(t * 25 + j) * 4, 0.8, (200, 205, 215))
        bubble(img, "Kitne log??", W / 4, 690, 0.62 + 0.03 * math.sin(t * 10), fs=48)
        mini_bench(d, 3 * W / 4, 1080, 1, 1.0, INK, wood=INK)
        chair(d, 3 * W / 4, 760, 0.9)
        person(d, 3 * W / 4, 640, 1.3, (60, 66, 84))
        scissors(img, 3 * W / 4 + 150, 610, 0.32, 14 + 12 * abs(math.sin(t * 9)), INK)
        check(d, 3 * W / 4, 430, 80, pop((k - 0.3) / 0.3) if k > 0.3 else 0)
        cross(d, W / 4, 430, 80, pop((k - 0.3) / 0.3) if k > 0.3 else 0)
        badge(d, "Bheed kam, kaam zyada!", W / 2, 1290, pop((k - 0.6) / 0.3) if k > 0.6 else 0, fill=GREEN, fs=60)
    else:  # CTA
        k = t - s6
        stripes(d)
        logo(img, 'y', max(1, int(330 * pop(k / 0.4))), W / 2, 360)
        if k > 0.2:
            ctext(d, "Salon owner ho?", W / 2, 600, F(int(70 * min(1, pop((k - .2) / .3)))), WH)
        if k > 0.6:
            ps = pop((k - .6) / .35); bw, bh = 820 * ps, 190 * ps
            d.rounded_rectangle((W / 2 - bw / 2, 770 - bh / 2, W / 2 + bw / 2, 770 + bh / 2), int(60 * ps) + 1, fill=Y)
            ctext(d, 'DM karo "JOIN"', W / 2, 770, F(max(10, int(84 * ps))), INK)
        if k > 1.4:
            s_ = min(1, pop((k - 1.4) / .3))
            ctext(d, "Kisi bhi shehar se", W / 2, 950, F(int(66 * s_)), Y)
            ctext(d, "@salonqueueapp", W / 2, 1060, F(50, False), WH)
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
        for tt in [0.0, 1.8, 3.0, 4.8, 5.9, 7.6, 10.0, 12.5, 14.0, 16.5]:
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
