"""2026-12-03 8 PM owner reel: 'Hello bhaiya, kitne log hain? Phir se wahi call!'
Incoming-call phone ringing in frame 1 -> barber with kaanchi + stacking call notifications -> QR poster on salon wall
-> customer token #18 (ghar se bhi) -> LIVE aage 3/2 + owner phone silent 'Calls kam, kaam zyada' -> logo + DM JOIN, kisi bhi shehar se.
Reuses helpers from r2026-11-26-1600.py, r2026-11-28-2000.py, r2026-11-30-2000.py, r2026-12-01-2000.py, r2026-12-02-2000.py.
Usage: python3 r2026-12-03-2000.py frames OUTDIR [timing.json] | python3 r2026-12-03-2000.py render out.mp4 [timing.json]
"""
import sys, json, math, subprocess, importlib.util, os
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__))
def _load(name, fn):
    s = importlib.util.spec_from_file_location(name, f'{HERE}/{fn}'); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
L = _load('lib', 'r2026-11-26-1600.py'); L2 = _load('lib2', 'r2026-11-28-2000.py'); L3 = _load('lib3', 'r2026-11-30-2000.py')
L4 = _load('lib4', 'r2026-12-01-2000.py'); L5 = _load('lib5', 'r2026-12-02-2000.py')
W, H, FPS, Y, INK, WH, GREY, F = L.W, L.H, L.FPS, L.Y, L.INK, L.WH, L.GREY, L.F
ease, pop, ctext, logo, phone, bubble, person, captions = L.ease, L.pop, L.ctext, L.logo, L.phone, L.bubble, L.person, L.captions
stripes, yellow = L2.stripes, L2.yellow
cen, counter = L3.cen, L3.counter
house, badge, token_screen = L4.house, L5.badge, L5.token_screen
RED = (226, 64, 64); GREEN = (40, 160, 80); LG = (225, 228, 235)

LINES = [
    "Hello bhaiya,|kitne log hain?|Phir se wahi call!",
    "Haath mein kaanchi...|aur phone bajta|hi ja raha.",
    "Salon ki wall pe|bas ek QR lagao.",
    "Customer token le...|ghar se bhi.",
    "Phone pe live dekhe,|aage kitne log.|Calls kam, kaam zyada!",
    "Salon owner?|Kisi bhi shehar se...|DM karo JOIN!",
]
DEFAULT_T = [[0.0, 2.6], [2.6, 5.4], [5.4, 7.6], [7.6, 9.8], [9.8, 13.4], [13.4, 16.8]]

def groups(T):
    out = []
    for li, (line, (a, b)) in enumerate(zip(LINES, T)):
        gs = line.split('|'); tot = sum(len(g) + 3 for g in gs); t = a
        for g in gs:
            dt = (b - a) * (len(g) + 3) / tot; out.append((t, t + dt, g, li)); t += dt
    return out

def handset(d, cx, cy, s, col):
    """simple phone-receiver glyph"""
    d.rounded_rectangle((cx - 34 * s, cy - 12 * s, cx + 34 * s, cy + 12 * s), int(12 * s), fill=col)
    d.rounded_rectangle((cx - 40 * s, cy - 4 * s, cx - 18 * s, cy + 22 * s), int(8 * s), fill=col)
    d.rounded_rectangle((cx + 18 * s, cy - 4 * s, cx + 40 * s, cy + 22 * s), int(8 * s), fill=col)

def call_screen(k):
    def content(dd, Lr, pw, ph):
        dd.rounded_rectangle((4, 4, pw - 4, ph - 4), 66, outline=Y, width=8)
        dd.rounded_rectangle((28, 28, pw - 28, ph - 28), 50, fill=(36, 41, 56))
        cen(dd, "Incoming call...", pw / 2, 120, F(36, False), (190, 196, 210))
        # avatar with ringing pulses
        cx, cy = pw / 2, 330
        for i in range(3):
            ph_ = (k * 1.6 + i / 3) % 1; r = 90 + 110 * ph_
            a = int(255 * (1 - ph_))
            dd.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(249, 200, 14, a), width=6)
        dd.ellipse((cx - 90, cy - 90, cx + 90, cy + 90), fill=(90, 98, 120))
        person(dd, cx, cy + 40, 1.3, WH)
        cen(dd, "Customer", pw / 2, 450, F(54), WH)
        cen(dd, "calling...", pw / 2, 515, F(36, False), (190, 196, 210))
        for x, col in ((pw / 2 - 120, RED), (pw / 2 + 120, GREEN)):
            dd.ellipse((x - 62, 700, x + 62, 824), fill=col); handset(dd, x, 760, 1.0, WH)
    return content

def scissors(d, cx, cy, s, ang, col=WH):
    """open scissors: two blades + finger rings, opening angle ang (deg)"""
    for sg in (1, -1):
        a = math.radians(sg * ang); ca, sa = math.cos(a), math.sin(a)
        tip = (cx + 230 * s * sa, cy - 230 * s * ca)
        px, py = 26 * s * ca, 26 * s * sa
        d.polygon([(cx - px, cy - py), (cx + px, cy + py), tip], fill=col)
        rc = (cx - 110 * s * sa, cy + 110 * s * ca)
        d.ellipse((rc[0] - 48 * s, rc[1] - 48 * s, rc[0] + 48 * s, rc[1] + 48 * s), outline=col, width=int(14 * s))
    d.ellipse((cx - 14 * s, cy - 14 * s, cx + 14 * s, cy + 14 * s), fill=Y)

def notif(img, txt, cx, cy, s):
    def fn(d, Lr):
        d.rounded_rectangle((10, 10, 830, 140), 34, fill=WH)
        d.ellipse((40, 35, 120, 115), fill=GREEN); handset(d, 80, 72, 0.75, WH)
        d.text((145, 30), "Incoming call", font=F(30, False), fill=GREY)
        d.text((145, 66), txt, font=F(44), fill=INK)
    r = L.scaled_layer(fn, s, cx, cy, (840, 150))
    if r: img.alpha_composite(*r)

def wall_poster(d, cx, cy, s):
    w, h = 520 * s, 700 * s
    d.rounded_rectangle((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), int(30 * s), fill=INK)
    ctext(d, "Token lo", cx, cy - h / 2 + 70 * s, F(60 * s), Y)
    q = 360 * s
    d.rounded_rectangle((cx - q / 2 - 22 * s, cy - q / 2 - 10 * s, cx + q / 2 + 22 * s, cy + q / 2 + 34 * s), int(20 * s), fill=WH)
    if s > 0.6: L.draw_qr(d, cx - q / 2, cy - q / 2 + 12 * s, q)
    ctext(d, "Scan karo", cx, cy + h / 2 - 70 * s, F(52 * s), WH)

def silent_phone(d, cx, cy, s):
    d.rounded_rectangle((cx - 90 * s, cy - 160 * s, cx + 90 * s, cy + 160 * s), int(30 * s), fill=INK)
    d.rounded_rectangle((cx - 74 * s, cy - 140 * s, cx + 74 * s, cy + 140 * s), int(22 * s), fill=(60, 66, 84))
    handset(d, cx, cy, 1.3 * s, WH)
    d.line([(cx - 70 * s, cy - 70 * s), (cx + 70 * s, cy + 70 * s)], fill=RED, width=int(16 * s))

def frame(t, T, G):
    img = Image.new('RGBA', (W, H), INK + (255,)); d = ImageDraw.Draw(img)
    s1, s2, s3, s4, s5, s6 = [a for a, b in T]
    if t < s2:  # HOOK: ringing phone on screen in frame 1
        stripes(d)
        ctext(d, "RING RING!", W / 2, 230, F(110), Y, 6)
        shake = 10 * math.sin(t * 60) if (t % 0.6) < 0.35 else 0
        phone(img, W / 2 + shake, 800, 0.86 + 0.04 * pop(t / 0.3), call_screen(t))
        bubble(img, "Kitne log hain?", 740, 440, 0.8 + 0.1 * pop(t / 0.3), dark=False, fs=54)
        badge(d, "Phir se call!", W / 2, 1300, pop((t - 0.9) / 0.3) if t > 0.9 else 0, fill=RED)
    elif t < s3:  # PROBLEM: kaanchi vs phone notifications
        stripes(d); k = t - s2; dur = s3 - s2
        ctext(d, "KAAM YA CALLS?", W / 2, 230, F(96), RED, 6, WH)
        scissors(d, 250, 740, 1.0, 30 + 10 * math.sin(k * 14))
        ctext(d, "Haath mein", 250, 1040, F(52), WH); ctext(d, "kaanchi", 250, 1100, F(60), Y)
        ns = ["Kitne log hain?", "Kitna time?", "Abhi aa jaun?", "Bhaiya, number?"]
        for i, txt in enumerate(ns):
            st = i * dur * 0.2
            if k > st:
                sh = 6 * math.sin(k * 50) if (k - st) < 0.4 else 0
                notif(img, txt, 700 + sh, 480 + i * 170, 0.64 * min(1, pop((k - st) / 0.25)))
        badge(d, "Call #" + str(min(9, 4 + int(k * 2))), 700, 1250, 1.0, fill=RED, fs=56)
    elif t < s6:  # SOLUTION on yellow
        d = yellow(img)
        logo(img, 'i', 170, 140, 250)
        if t < s4:  # QR on the wall
            k = t - s3
            ctext(d, "Wall pe ek QR", W / 2 + 70, 250, F(72), INK)
            d.rectangle((0, 420, W, 1330), fill=(236, 226, 205))
            for yy in range(480, 1330, 110): d.line([(0, yy), (W, yy)], fill=(222, 210, 186), width=4)
            wall_poster(d, W / 2, 870, max(0.05, min(1.08, pop(k / 0.35))))
        elif t < s5:  # customer takes token from home
            k = t - s4; dur = s5 - s4
            ctext(d, "Customer token le", W / 2 + 70, 250, F(64), INK)
            phone(img, W / 2 - 150, 860, 0.92, _token(k))
            if k > dur * 0.3:
                ss = max(0.05, min(1, pop((k - dur * 0.3) / 0.3)))
                house(d, 830, 800, 1.2 * ss)
                ctext(d, "Ghar se bhi!", 830, 1010, F(int(60 * ss)), INK)
        else:  # LIVE count + owner phone silent
            k = t - s5; dur = s6 - s5
            seg = dur * 0.55 / 2; n = 3 if k < seg else 2
            ctext(d, "LIVE: aage kitne log", W / 2 + 70, 250, F(62), INK)
            phone(img, 380, 840, 0.85, counter(n, k, seg, "Token #18"))
            if k > dur * 0.45:
                ss = max(0.05, min(1, pop((k - dur * 0.45) / 0.3)))
                silent_phone(d, 840, 760, ss)
                ctext(d, "Calls kam,", 840, 1010, F(int(58 * ss)), INK)
                ctext(d, "kaam zyada!", 840, 1080, F(int(58 * ss)), (170, 40, 40))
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

def _token(k):
    def content(dd, Lr, pw, ph):
        cen(dd, "Aapka token", pw / 2, 200, F(48), GREY)
        sc = pop(k / 0.3); f = F(max(10, int(190 * sc)))
        b = dd.textbbox((0, 0), "#18", font=f); dd.text((pw / 2 - (b[2] + b[0]) / 2, 420 - (b[3] + b[1]) / 2), "#18", font=f, fill=INK)
        dd.rounded_rectangle((90, 580, pw - 90, 660), 40, fill=GREEN); cen(dd, "Confirmed", pw / 2, 590, F(44), WH)
        cen(dd, "No app download", pw / 2, 720, F(36, False), GREY)
    return content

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
        for tt in [0.0, 1.5, S[1] + 0.3, S[1] + 2.2, S[2] + 0.2, S[2] + 1.5, S[3] + 1.5, S[4] + 0.8, S[4] + 3.0, S[5] + 0.1, S[5] + 2.5]:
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
