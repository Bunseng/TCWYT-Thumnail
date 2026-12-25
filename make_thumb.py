"""Dota 2 troll-face thumbnail builder (1280x720). Full guide: STYLE.md
Usage: python make_thumb.py configs/axe.json

Where this style comes from:
- youtube.com/@Rizpol: 2-3 huge white words, one funny cartoon face,
  and a hero + coins + item strip. Inspiration only: new words, new drawings.
- references/first-sample.jpg: the inventory slots and green rock background,
  used when a build has two or more items.
- Official Dota 2 portraits and item icons from Valve.
- Hero look: flat 2D cartoon, thick ink lines, misshapen troll face.
"""
import json, os, sys
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

K = os.path.dirname(os.path.abspath(__file__))
FONT = '/System/Library/Fonts/Avenir Next.ttc'
TINTS = {'green': (22, 85, 30), 'purple': (70, 28, 120), 'blue': (12, 75, 105),
         'red': (125, 18, 35), 'orange': (130, 65, 12)}  # RGB
IDX = next(i for i in range(12) if ImageFont.truetype(FONT, 20, index=i).getname()[1] == 'Heavy')

def path(p): return p if os.path.isabs(p) else os.path.join(K, p)
def load(p, flag=cv2.IMREAD_COLOR):
    i = cv2.imread(path(p), flag)
    if i is None: sys.exit(f'Cannot read image: {path(p)}')
    return i
def soft(m, s): return cv2.GaussianBlur(m, (0, 0), s)[..., None]

def upscale(i):
    """Enlarge a tiny official icon to at least 500px wide, keeping edges crisp."""
    while i.shape[1] < 500:
        i = cv2.bilateralFilter(cv2.resize(i, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC), 7, 28, 3)
        i = cv2.addWeighted(i, 1.8, cv2.GaussianBlur(i, (0, 0), 2.2), -.8, 0)
    return i

def cover(i, w, h, fx=.5):
    k = max(w / i.shape[1], h / i.shape[0])
    i = cv2.resize(i, (int(np.ceil(i.shape[1]*k)), int(np.ceil(i.shape[0]*k))), interpolation=cv2.INTER_AREA)
    x = int((i.shape[1] - w) * fx)
    return i[:h, x:x+w]

def text_line(im, t, h, cx, cy, maxw=610, angle=2):
    S, st = 2, 2
    f = ImageFont.truetype(FONT, 400, index=IDX); b = f.getbbox(t, anchor='ls', stroke_width=st)
    k = min(h*S/(b[3]-b[1]), maxw*S/(b[2]-b[0]))
    f = ImageFont.truetype(FONT, int(400*k), index=IDX); b = f.getbbox(t, anchor='ls', stroke_width=st)
    w, hh = b[2]-b[0]+100, b[3]-b[1]+100
    m = Image.new('L', (w, hh))
    ImageDraw.Draw(m).text((50-b[0], 50-b[1]), t, font=f, fill=255, anchor='ls', stroke_width=st, stroke_fill=255)
    dark = m.filter(ImageFilter.MaxFilter(13)); L = Image.new('RGBA', (w, hh))
    L.paste((0, 0, 0, 255), (10, 12), dark.crop((0, 0, w-10, hh-12)))
    L.paste((0, 0, 0, 255), (0, 0), dark); L.paste((255, 255, 255, 255), (0, 0), m)
    L = L.rotate(angle, Image.BICUBIC, expand=True); L = L.resize((L.width//S, L.height//S), Image.LANCZOS)
    im.paste(L, (cx-L.width//2, cy-L.height//2), L)

def line_height(t, h, maxw=610):
    """Real drawn height of a line once it is limited by width."""
    b = ImageFont.truetype(FONT, 400, index=IDX).getbbox(t, anchor='ls', stroke_width=2)
    return (b[3]-b[1]) * min(h/(b[3]-b[1]), maxw/(b[2]-b[0]))

def coin(dr, x, y, S):
    x, y, rx, ry, t, k = x*S, y*S, 33*S, 17*S, 11*S, 3*S
    for c, g in (((40, 22, 0), k), ((176, 104, 8), 0)):
        dr.ellipse((x-rx-g, y+t-ry-g, x+rx+g, y+t+ry+g), fill=c); dr.rectangle((x-rx-g, y, x+rx+g, y+t), fill=c)
        dr.ellipse((x-rx-g, y-ry-g, x+rx+g, y+ry+g), fill=c)
    dr.ellipse((x-rx, y-ry, x+rx, y+ry), fill=(255, 205, 60))
    dr.ellipse((x-rx*.68, y-ry*.66, x+rx*.68, y+ry*.66), fill=(232, 160, 28))

def strip(im, portrait, item, focus, cx=335, cy=622):
    S, W, H = 2, 1200, 300; h = 126*S
    P = Image.new('RGBA', (W, H), (200, 206, 214, 255)); g = np.linspace(0, 1, H-16)[:, None, None]
    P.paste(Image.fromarray(np.repeat(np.array([62, 70, 84])*(1-g)+np.array([30, 35, 45])*g, W-16, 1).astype(np.uint8)), (8, 8))
    P.paste(Image.fromarray(cover(upscale(portrait), 224*S, h, focus)[:, :, ::-1].copy()), (12*S, 12*S))
    P.paste(Image.fromarray(cover(upscale(item), 173*S, h)[:, :, ::-1].copy()), (415*S, 12*S))
    dr = ImageDraw.Draw(P)
    for dx, y in ((0, 48), (-32, 82), (32, 82)): coin(dr, 325+dx, y, S)
    pad = Image.new('RGBA', (W+160, H+160)); pad.paste(P, (80, 80)); pad = pad.rotate(2, Image.BICUBIC, expand=True)
    pad = pad.resize((pad.width//S, pad.height//S), Image.LANCZOS); pos = (cx-pad.width//2, cy-pad.height//2)
    im.paste((0, 0, 0), (pos[0]+6, pos[1]+8), pad.getchannel('A').filter(ImageFilter.GaussianBlur(9))); im.paste(pad, pos, pad)

def build(c):
    items = [load(p) for p in c['items']]; grid = len(items) > 1
    q = load(c['character'], cv2.IMREAD_UNCHANGED).astype(np.float32)
    if q.shape[2] != 4 or q[..., 3].min() > 200: sys.exit('Character must be a PNG with a transparent background')
    sc, ox = c.get('scale', .8), c.get('x', 230); a = np.clip(q[..., 3:]/254, 0, 1)
    W, H = int(q.shape[1]*sc), int(q.shape[0]*sc)
    pm = cv2.resize(q[..., :3]*a, (W, H), interpolation=cv2.INTER_AREA); a = cv2.resize(a, (W, H), interpolation=cv2.INTER_AREA)
    C = np.zeros((720, 1280, 3), np.float32); A = np.zeros((720, 1280), np.float32); w, h = min(W, 1280-ox), min(H, 720)
    C[:h, ox:ox+w] = pm[:h, :w]; A[:h, ox:ox+w] = a[:h, :w]; A3 = A[..., None]
    r = cv2.resize(load('assets/rock.png'), (1280, 853), interpolation=cv2.INTER_AREA)[100:820].astype(np.float32).mean(2, keepdims=True)
    t = c.get('tint', 'green'); t = TINTS[t] if isinstance(t, str) else t
    bg = np.clip(1+.42*(r-r.mean())/r.std(), .1, 2.4)*np.array(t[::-1])*(.36+.74*np.clip((np.arange(1280)-520)/300, 0, 1)[None, :, None])
    if grid:
        G = load('assets/grid.png').astype(np.float32)
        slots = [(21, 358, 226), (264, 358, 222), (500, 358, 221), (21, 536, 226), (264, 536, 222), (500, 536, 221)]
        if len(items) > 6: sys.exit('At most 6 items fit in the grid')
        for (x, y, w0), it in zip(slots, items):
            h0 = 174 if y == 358 else 161; b = cover(upscale(it), w0, h0).astype(np.float32)
            yy, xx = np.mgrid[0:h0, 0:w0]; e = np.minimum.reduce([yy, xx, h0-1-yy, w0-1-xx])
            G[y:y+h0, x:x+w0] = b*np.clip(.35+e/8, 0, 1)[..., None]
        bg[318:] = G[318:]
    bg *= 1-.45*soft(A, 14)
    d = soft(cv2.dilate(A, np.ones((5, 5))), .8)*.75; bg = bg*(1-d)+np.array([215, 205, 205])*d
    im = Image.fromarray(np.clip(bg*(1-A3)+np.clip((C-A3*127)*1.08+A3*127, 0, 255), 0, 255).astype(np.uint8)[:, :, ::-1].copy())
    lines = c['text']; n = len(lines)
    lay = [(132, 88), (132, 232)][:n] if grid else {1: [(218, 260)], 2: [(190, 140), (190, 372)], 3: [(146, 92), (146, 256), (146, 420)]}.get(n, [])
    if len(lay) != n: sys.exit('Text: up to 2 lines with the grid, up to 3 with the strip')
    cx, strip_at = 350, (335, 622)
    if n == 2 and not grid:
        # Two lines: tight text, strip centred under it, whole block centred vertically
        cx, gap, strip_gap, strip_h = 345, 20, 42, 150
        hs = [line_height(s.upper(), 190) for s in lines]
        y = (720 - (sum(hs)+gap+strip_gap+strip_h)) / 2
        lay = [(190, int(y+hs[0]/2)), (190, int(y+hs[0]+gap+hs[1]/2))]
        strip_at = (cx, int(y+sum(hs)+gap+strip_gap+strip_h/2))
    for s, (h, cy) in zip(lines, lay): text_line(im, s.upper(), h, cx, cy)
    if not grid: strip(im, load(c['portrait']), items[0], c.get('portrait_focus', .5), *strip_at)
    out = path(c['output']); os.makedirs(os.path.dirname(out), exist_ok=True); im.save(out); print('Saved', out)

if __name__ == '__main__':
    if len(sys.argv) != 2: sys.exit(__doc__)
    build(json.load(open(sys.argv[1])))
