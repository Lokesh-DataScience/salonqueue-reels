"""2026-12-16 8 PM customer reel: '31st ki party se pehle haircut?'
Hook: confetti + 31 DEC calendar + party poppers + salon front with crowd badge ->
problem: queue of people growing out of the salon door, 'aage 14 log' sign, clock ->
yellow: home sofa + phone link -> Token #21 -> LIVE aage 4..1 -> mirror/party-ready + chair ->
CTA logo + token link bio mein + salon list pe nahi? unhe tag karo.
Usage: python3 r2026-12-16-2000.py frames OUTDIR [timing.json] | python3 r2026-12-12-2000.py render out.mp4 [timing.json]
"""
import sys, json, math, subprocess, importlib.util, os
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__))
def _load(name, fn):
    s = importlib.util.spec_from_file_location(name, f'{HERE}/{fn}'); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
L = _load('lib', 'r2026-11-26-1600.py'); L2 = _load('lib2', 'r2026-11-28-2000.py'); L3 = _load('lib3', 'r2026-11-30-2000.py')
L4 = _load('lib4', 'r2026-12-02-2000.py'); L5 = _load('lib5', 'r2026-12-04-2000.py'); L8 = _load('lib8', 'r2026-12-08-2000.py')
W, H, FPS, Y, INK, WH, GREY, F = L.W, L.H, L.FPS, L.Y, L.INK, L.WH, L.GREY, L.F
pop, ctext, logo, phone, bubble, person, captions = L.pop, L.ctext, L.logo, L.phone, L.bubble, L.person, L.captions
stripes, yellow, chair, chai = L2.stripes, L2.yellow, L2.chair, L2.chai
cen, counter, browser = L3.cen, L3.counter, L3.browser
badge = L4.badge
salon_icon = L5.salon_icon
scissors = L8.scissors
RED = (226, 64, 64); GREEN = (40, 160, 80); WOOD = (120, 90, 60); DARK2 = (44, 49, 64)


LINES = [
    "31st ki party|se pehle haircut?",
    "Poora shehar yahi soch raha...|line dekho!",
    "Is baar ghar se token lo...|no app download.",
    "Phone pe live dekho...|aage kitne log.",
    "Aage 1 bacha?|Tab niklo... party ready!",
    "Token link bio mein.|Aapka salon list pe nahi?|Unhe tag karo!",
]
DEFAULT_T = [[0.0, 2.4], [2.4, 5.3], [5.3, 8.4], [8.4, 11.2], [11.2, 14.0], [14.0, 18.0]]
CONF = [(Y, ), (RED, ), (WH, ), ((80, 170, 240), ), (GREEN, )]
import random
_r = random.Random(7)
PIECES = [(_r.uniform(40, 1040), _r.uniform(-400, 1900), _r.uniform(60, 160), _r.choice([Y, RED, WH, (80, 170, 240), GREEN]), _r.uniform(0, 6.28)) for _ in range(70)]

def groups(T):
    out = []
    for li, (line, (a, b)) in enumerate(zip(LINES, T)):
        gs = line.split('|'); tot = sum(len(g) + 3 for g in gs); t = a
        for g in gs:
            dt = (b - a) * (len(g) + 3) / tot; out.append((t, t + dt, g, li)); t += dt
    return out

def confetti(d, t, top=150, bot=1500, n=70):
    for x, y0, sp, c, ph in PIECES[:n]:
        y = top + (y0 + sp * t) % (bot - top)
        a = ph + t * 3; w = 18 * abs(math.cos(a)) + 4
        d.rectangle((x - w / 2, y - 7, x + w / 2, y + 7), fill=c)

def cal(d, cx, cy, s):
    d.rounded_rectangle((cx - 170 * s, cy - 190 * s, cx + 170 * s, cy + 190 * s), int(30 * s), fill=WH)
    d.rounded_rectangle((cx - 170 * s, cy - 190 * s, cx + 170 * s, cy - 80 * s), int(30 * s), fill=RED)
    d.rectangle((cx - 170 * s, cy - 110 * s, cx + 170 * s, cy - 80 * s), fill=RED)
    for x in (cx - 90 * s, cx + 90 * s): d.rounded_rectangle((x - 14 * s, cy - 220 * s, x + 14 * s, cy - 160 * s), int(10 * s), fill=GREY)
    ctext(d, "DEC", cx, cy - 135 * s, F(max(8, int(62 * s))), WH)
    ctext(d, "31", cx, cy + 50 * s, F(max(8, int(200 * s))), INK)

def popper(d, cx, cy, s, ang):
    ca, sa = math.cos(ang), math.sin(ang)
    def R(x, y): return (cx + x * ca - y * sa, cy + x * sa + y * ca)
    d.polygon([R(-30 * s, 0), R(30 * s, 0), R(0, 150 * s)], fill=Y)
    for k in range(3):
        y = 30 * s + k * 38 * s; w = 30 * s * (1 - y / (150 * s))
        d.line([R(-w, y), R(w, y + 12 * s)], fill=RED, width=max(1, int(9 * s)))

def queue(d, n, t, y=1150, col=WH):
    for i in range(n):
        x = 380 + i * 105
        if x > 1080: x = 380 + (i - 7) * 105; yy = y + 150
        else: yy = y
        bob = 4 * math.sin(t * 5 + i)
        person(d, x, yy + bob, 1.2, col if i % 3 else (200, 205, 215))

def token_screen(k):
    def content(dd, Lr, pw, ph):
        cen(dd, "Aapka token", pw / 2, 200, F(48), GREY)
        sc = pop(k / 0.3); f = F(max(10, int(190 * sc)))
        b = dd.textbbox((0, 0), "#21", font=f); dd.text((pw / 2 - (b[2] + b[0]) / 2, 420 - (b[3] + b[1]) / 2), "#21", font=f, fill=INK)
        dd.rounded_rectangle((90, 580, pw - 90, 660), 40, fill=GREEN); cen(dd, "Confirmed", pw / 2, 590, F(44), WH)
        cen(dd, "No app download", pw / 2, 720, F(36, False), GREY)
    return content

def home_guy(d, cx, cy, s):
    d.rounded_rectangle((cx - 230 * s, cy - 40 * s, cx + 230 * s, cy + 130 * s), int(40 * s), fill=(90, 120, 190))
    d.rounded_rectangle((cx - 270 * s, cy - 110 * s, cx - 190 * s, cy + 130 * s), int(30 * s), fill=(70, 100, 170))
    d.rounded_rectangle((cx - 230 * s, cy - 170 * s, cx + 230 * s, cy - 30 * s), int(30 * s), fill=(70, 100, 170))
    person(d, cx - 40 * s, cy - 10 * s, 1.6 * s, WH)

def frame(t, T, G):
    img = Image.new('RGBA', (W, H), INK + (255,)); d = ImageDraw.Draw(img)
    s1, s2, s3, s4, s5, s6 = [a for a, b in T]
    if t < s2:  # HOOK
        stripes(d); confetti(d, t, top=360)
        ctext(d, "31st KI PARTY?", W / 2, 250, F(110), Y, 6)
        cal(d, 330, 740, 1.0 + 0.06 * pop(t / 0.3))
        popper(d, 150, 1060, 1.0, -0.5); popper(d, 560, 1080, 0.9, 0.45)
        salon_icon(d, 800, 760, 1.25)
        badge(d, "Haircut pehle!", 800, 1000, 0.9 + 0.05 * math.sin(t * 10), fill=Y, fg=INK, fs=56)
        d = ImageDraw.Draw(img)
    elif t < s3:  # PROBLEM: queue grows
        stripes(d); k = t - s2; dur = s3 - s2
        ctext(d, "POORA SHEHAR...", W / 2, 240, F(100), Y, 6)
        salon_icon(d, 200, 860, 1.4)
        n = min(14, 3 + int(k / dur * 16))
        queue(d, n, t, y=960)
        if k > dur * 0.35:
            badge(d, f"Aage {max(9, n)} log!", W / 2 + 120, 560, pop((k - dur * 0.35) / 0.25) * 0.95 + 0.03 * math.sin(t * 12))
        d = ImageDraw.Draw(img)
    elif t < s6:  # SOLUTION on yellow
        d = yellow(img)
        logo(img, 'i', 170, 140, 250)
        if t < s4:
            k = t - s3; dur = s4 - s3
            ctext(d, "Ghar se token!" if k > dur * 0.5 else "Is baar smart", W / 2 + 70, 250, F(68), INK)
            home_guy(d, 330, 1130, 0.95 * max(0.05, min(1, pop(k / 0.3))))
            if k < dur * 0.5:
                phone(img, 770, 760, 0.62 + 0.1 * pop(k / 0.3), browser(k, k > dur * 0.3))
            else:
                phone(img, 770, 760, 0.72, token_screen(k - dur * 0.5))
        elif t < s5:
            k = t - s4; dur = s5 - s4
            seg = dur / 4; n = max(1, 4 - int(k / seg))
            ctext(d, "LIVE: aage kitne log", W / 2 + 70, 250, F(62), INK)
            home_guy(d, 330, 1130, 0.95)
            phone(img, 770, 720, 0.62, counter(n, k, seg, "Token #21"))
        else:
            k = t - s5; dur = s6 - s5
            ctext(d, "Party ready!", W / 2 + 70, 250, F(72), INK)
            confetti(d, t, top=330, bot=1250, n=40)
            chair(d, W / 2, 1000, 1.4 * max(0.05, min(1, pop(k / 0.3))))
            if k > 0.2: person(d, W / 2, 830, 1.7 * max(0.05, min(1, pop((k - 0.2) / 0.3))), WH)
            popper(d, 260, 760, 0.9, -0.4); popper(d, 820, 760, 0.9, 0.4)
            badge(d, "Line nahi, seedha kursi!", W / 2, 1290, pop((k - 0.35) / 0.3) if k > 0.35 else 0, fill=GREEN, fs=56)
        d = ImageDraw.Draw(img)
    else:  # CTA
        k = t - s6
        stripes(d); confetti(d, t, top=560, n=30)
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
        for tt in [0.0, 1.5, 3.0, 4.8, 5.6, 7.5, 10.0, 12.8, 15.0, 17.5]:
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
