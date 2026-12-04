import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from px import Canvas
PAL = {
 'dark': dict(wall='#232a3b', wall2='#1f2535', floor='#2b2118', floor2='#33261f', cream='#f4e9d4', ink='#11151d',
              frame='#3b4252', screen='#0b0e14', seat='#943119', seat2='#6e2412', wood='#563a27', wood2='#6b4a32',
              metal='#9198a1', metal2='#c9d1d9', hint='#7ee787', line='#3b4252', gold='#f2cc60'),
 'light': dict(wall='#e6dac6', wall2='#dfd2bc', floor='#b88a5c', floor2='#c79a6b', cream='#fff8ea', ink='#3d3226',
              frame='#5b6472', screen='#1a1d24', seat='#b5683d', seat2='#8a4a27', wood='#6f4628', wood2='#8a5a36',
              metal='#9198a1', metal2='#c9d1d9', hint='#2da44e', line='#b9aa90', gold='#c98a12'),
}
PAPER, INK2, RED, YEL, GRN, CYAN = '#f5f0d8', '#2b2118', '#e34c26', '#f2cc60', '#7ee787', '#56d4dd'
W, H = 220, 70

def base(p, name):
    c = Canvas(W, H)
    c.rect(0, 0, W, H, p['wall'])
    for x in range(0, W, 8): c.rect(x, 0, 1, H, p['wall2'])
    tw = Canvas.text_w(name, 2)
    c.rect(8, 5, tw+10, 20, p['ink']); c.rect(10, 7, tw+6, 16, p['cream'])
    c.text(13, 8, name, p['ink'], 2)
    return c, 8+tw+10      # canvas, right edge of the nameplate

def floor(c, p, y=58):
    c.rect(0, y, W, H-y, p['floor']); c.rect(0, y, W, 1, p['floor2'])
    for x in range(0, W, 40): c.rect(x+6, y+6, 30, 1, p['floor2'])

def monitor(c, p, x, y, w, h):
    c.rect(x-2, y-2, w+4, h+4, p['frame']); c.rect(x, y, w, h, p['screen'])

def reeltime(p):
    c, _ = base(p, 'REELTIME')
    sx, sy, sw, sh = 124, 7, 88, 32
    monitor(c, p, sx, sy, sw, sh)
    t = '1:24:55'; c.text(sx+(sw-Canvas.text_w(t, 2))//2, sy+7, t, '#f4e9d4', 2)
    bx, by = sx+10, sy+25
    c.rect(bx, by, sw-20, 4, '#30363d')
    for i in range(0, 30, 3): c.rect(bx+1+i, by+1, 2, 2, '#f4e9d4')
    c.rect(sx+3, sy+3, 2, 2, RED)
    tx, ty = 8, 29
    c.rect(tx, ty, 78, 15, p['ink']); c.rect(tx+1, ty+1, 76, 13, PAPER)
    c.text(tx+4, ty+4, 'F6', INK2); c.text(tx+20, ty+4, '21:40', INK2)
    for y in range(ty+1, ty+14, 2): c.px(tx+54, y, RED)
    for i, w in enumerate([1,2,1,1,2,1,2,1,1]): c.rect(tx+57+i*2+(i//2), ty+3, w, 9, INK2)
    floor(c, p)
    for k, x in enumerate(range(6, W-10, 14)):
        lit = (k == 5); body = YEL if lit else p['seat']; edge = '#9d923b' if lit else p['seat2']
        c.rect(x+1, 48, 10, 1, edge); c.rect(x, 49, 12, 11, body)
        c.rect(x, 59, 12, 2, edge); c.rect(x-1, 54, 1, 7, edge); c.rect(x+12, 54, 1, 7, edge)
    return c, 'ReelTime: a cinema screen counting down a focus session, a torn ticket and a row of seats with one lit'

def thumbstap(p):
    c, _ = base(p, 'THUMBSTAP')
    # floating app grid
    gx, gy, gw, gh = 134, 7, 78, 30
    monitor(c, p, gx, gy, gw, gh)
    c.rect(gx+22, gy+2, 34, 3, '#30363d')                               # search field
    cols = ['#4f8cff', '#f2cc60', '#7ee787', '#e34c26', '#b083f0', '#56d4dd', '#f778ba']
    k = 0
    for r in range(3):
        for q in range(7):
            x, y = gx+5+q*10, gy+8+r*7
            if (r, q) == (1, 3):
                c.rect(x-1, y-1, 8, 7, '#ffffff'); c.rect(x, y, 6, 5, '#4f8cff')
            else:
                c.rect(x, y, 6, 5, cols[(k*3+r) % 7])
            k += 1
    # desk
    c.rect(0, 58, W, 2, p['wood2']); c.rect(0, 60, W, 10, p['wood'])
    # trackpad seen from above, with the wide contact a thumb leaves
    c.rect(13, 31, 70, 24, p['metal']); c.rect(12, 32, 72, 22, p['metal']); c.rect(13, 32, 70, 21, p['metal2'])
    for dy, x0, w in ((0, 44, 12), (1, 41, 18), (2, 39, 22), (3, 39, 22), (4, 41, 18), (5, 44, 12)):
        c.rect(x0-1, 39+dy, w+2, 1, p['frame'])
    c.rect(43, 38, 14, 1, p['frame']); c.rect(43, 45, 14, 1, p['frame'])
    for dy, x0, w in ((0, 44, 12), (1, 41, 18), (2, 39, 22), (3, 39, 22), (4, 41, 18), (5, 44, 12)):
        c.rect(x0, 39+dy, w, 1, YEL)
    # dotted link from the pad to the grid
    for x in range(87, 131, 3): c.px(x, 34, p['metal'])
    c.text(134, 45, '> TAP TAP', p['hint'])
    return c, 'Thumbstap: a thumb contact on a trackpad opens a floating grid of apps'

PIG = ["..PP....PP..",
       ".PPPPPPPPPP.",
       "WPPPPPPPPPPW",
       "WPKPPPPPPKPW",
       "WPPPSSSSPPPW",
       "WPPSDSSDSPPW",
       "WPPPSSSSPPPW",
       ".WPPPPPPPPW."]
def sobi(p):
    c, _ = base(p, 'SOBI TRIBUNAL')
    floor(c, p)
    # judge's bench
    c.rect(112, 44, 100, 3, p['wood2']); c.rect(114, 47, 96, 13, p['wood'])
    for x in (122, 150, 178): c.rect(x, 50, 20, 7, p['wood2'])
    # pig judge
    px0, py0 = 150, 28
    c.rect(px0+2, py0+14, 20, 4, '#11151d')                              # robe
    c.sprite(px0, py0, PIG, {'P': '#f4a6b8', 'K': '#2b2118', 'S': '#e87f9a', 'D': '#943119', 'W': '#f5f0d8'}, 2)
    c.rect(px0+10, py0+15, 4, 2, '#f5f0d8')                              # collar
    # gavel raised on the right
    c.rect(186, 30, 12, 6, p['wood2']); c.rect(185, 31, 1, 4, YEL); c.rect(198, 31, 1, 4, YEL)
    c.rect(191, 36, 2, 8, p['wood2'])
    # scales emblem on the left of the bench
    c.rect(128, 30, 1, 14, p['gold']); c.rect(121, 31, 15, 1, p['gold'])
    c.rect(119, 35, 6, 1, p['gold']); c.rect(132, 35, 6, 1, p['gold'])
    for x in (121, 123, 134, 136): c.rect(x, 32, 1, 3, p['gold'])
    # receipt (the evidence)
    rx, ry = 12, 30
    c.rect(rx, ry, 30, 24, p['ink']); c.rect(rx+1, ry+1, 28, 23, PAPER)
    for i, w in enumerate((18, 22, 14, 20, 10)): c.rect(rx+4, ry+4+i*4, w, 1, '#9198a1')
    for x in range(rx+1, rx+29, 4): c.rect(x, ry+24, 2, 1, PAPER)
    # verdict sheet with a seal
    vx, vy = 56, 34
    c.rect(vx, vy, 34, 20, p['ink']); c.rect(vx+1, vy+1, 32, 18, PAPER)
    for i, w in enumerate((20, 16, 22)): c.rect(vx+4, vy+4+i*4, w, 1, '#9198a1')
    c.rect(vx+22, vy+10, 8, 8, '#943119'); c.rect(vx+23, vy+9, 6, 10, '#943119'); c.rect(vx+24, vy+12, 4, 4, RED)
    return c, 'Sobi Tribunal: a pig judge at the bench with a gavel, a receipt as evidence and a sealed verdict'

def speakup(p):
    c, _ = base(p, 'SPEAKUP')
    floor(c, p)
    # replay viewer
    vx, vy, vw, vh = 150, 7, 62, 32
    monitor(c, p, vx, vy, vw, vh)
    for i in range(7): c.rect(vx+26+i, vy+8+i if i < 4 else vy+8+i, 1, 13-2*i if i < 7 else 1, '#f4e9d4') if 13-2*i > 0 else None
    c.rect(vx+6, vy+26, vw-12, 2, '#30363d'); c.rect(vx+6, vy+26, 22, 2, '#b083f0'); c.rect(vx+27, vy+25, 2, 4, '#f4e9d4')
    # coaching note bubble
    bx, by = 106, 9
    c.rect(bx, by, 36, 18, p['ink']); c.rect(bx+1, by+1, 34, 16, PAPER)
    c.rect(bx+6, by+18, 4, 2, p['ink']); c.rect(bx+7, by+17, 2, 2, PAPER)
    for i, w in enumerate((24, 18, 26)): c.rect(bx+4, by+4+i*4, w, 1, '#b083f0' if i == 1 else '#9198a1')
    # waveform, one stretch marked as the moment being discussed
    hs = [3,6,10,5,8,14,9,4,7,12,18,13,8,16,20,12,6,9,15,10,5,8,12,6,3,7,11,5,9,4,6,3]
    for i, h in enumerate(hs):
        x = 10 + i*4; mark = 9 <= i <= 15
        c.rect(x, 44-h//2, 2, h, p['gold'] if mark else p['metal'])
    c.rect(44, 31, 1, 25, p['line']); c.rect(72, 31, 1, 25, p['line'])
    # link from the marked stretch to the viewer
    c.rect(72, 55, 109, 1, p['line']); c.rect(180, 41, 1, 15, p['line'])
    c.text(76, 29, '00:31', p['hint'])
    return c, 'SpeakUp: a speech waveform with one stretch marked, linked to a coaching note and a replay viewer'

def vispresso(p):
    c, _ = base(p, 'VISPRESSO')
    floor(c, p, 60)
    # source preview: sea, sun, rocks
    vx, vy, vw, vh = 134, 6, 78, 28
    monitor(c, p, vx, vy, vw, vh)
    c.rect(vx, vy, vw, 12, '#3b5b8c'); c.rect(vx, vy+12, vw, 4, '#e8a65d'); c.rect(vx, vy+16, vw, 12, '#1f4068')
    c.rect(vx+50, vy+9, 8, 5, YEL); c.rect(vx+51, vy+8, 6, 7, YEL)
    for i in range(0, 40, 6): c.rect(vx+34+i, vy+19+(i % 4), 5, 1, '#e8a65d')
    c.rect(vx, vy+18, 20, 10, '#30363d'); c.rect(vx+4, vy+15, 12, 3, '#30363d'); c.rect(vx+20, vy+22, 10, 6, '#30363d')
    c.rect(vx+2, vy+2, 5, 3, RED)                                        # app mark
    # timeline strip
    tx, ty, tw_, th = 8, 40, 204, 14
    c.rect(tx, ty, tw_, th, p['ink']); c.rect(tx+1, ty+1, tw_-2, th-2, '#30363d')
    for i in range(0, tw_-4, 17):
        x = tx+2+i
        sel = 66 <= i <= 125
        c.rect(x, ty+3, 15, 8, '#3b5b8c' if sel else '#232a3b'); c.rect(x, ty+8, 15, 3, '#1f4068' if sel else '#1a2030')
    sx0, sx1 = tx+69, tx+138
    c.rect(sx0, ty+1, sx1-sx0, 1, CYAN); c.rect(sx0, ty+th-2, sx1-sx0, 1, CYAN)
    c.rect(sx0-2, ty, 3, th, RED); c.rect(sx1-1, ty, 3, th, RED)
    c.rect(tx+112, ty-2, 1, th+4, '#ffffff'); c.rect(tx+110, ty-3, 5, 2, '#ffffff')
    for i in range(0, tw_, 8): c.rect(tx+i, ty+th+1, 1, 2 if i % 40 else 3, p['metal'])
    c.text(10, 30, 'IN 00:31', p['hint']); c.text(62, 30, 'OUT 00:58', p['hint'])
    return c, 'Vispresso: a source preview above a timeline with a selected clip, in and out handles and a playhead'

CAT = ["G.....G.....",
       "GG...GG.....",
       "GGGGGGG.....",
       "GYGGGYG.....",
       "GGGNGGG.....",
       ".GGGGG......",
       ".GDGDG......",
       "GGWWWGG.....",
       "GGWWWGG...G.",
       "GGWWWGG...G.",
       "GGGGGGG..GG.",
       "GGGGGGGGGG.."]
def shelf_objects(c, p, cx, sy):
    """One object per project, standing on a shelf whose top is at sy."""
    y = sy-16
    x = cx[0]-13                                                        # ReelTime: a ticket
    c.rect(x, y, 26, 16, p['ink']); c.rect(x+1, y+1, 24, 14, PAPER)
    c.text(x+3, y+5, 'F6', INK2)
    for yy in range(y+1, y+15, 2): c.px(x+17, yy, RED)
    for i in range(3): c.rect(x+19+i*2, y+3, 1, 10, INK2)
    x = cx[1]-13                                                        # Thumbstap: a trackpad with a thumb contact
    c.rect(x, y, 26, 16, p['metal']); c.rect(x+1, y+1, 24, 13, p['metal2'])
    c.rect(x+9, y+5, 8, 1, p['frame']); c.rect(x+7, y+6, 12, 3, p['frame']); c.rect(x+9, y+9, 8, 1, p['frame'])
    c.rect(x+8, y+6, 10, 3, YEL)
    x = cx[2]-12                                                        # Sobi Tribunal: the pig judge
    c.sprite(x, y, PIG, {'P': '#f4a6b8', 'K': '#2b2118', 'S': '#e87f9a', 'D': '#943119', 'W': '#f5f0d8'}, 2)
    x = cx[3]-13                                                        # SpeakUp: a waveform plaque
    c.rect(x, y, 26, 16, p['frame']); c.rect(x+1, y+1, 24, 14, '#0b0e14')
    for i, h in enumerate([2, 4, 8, 5, 10, 12, 7, 9, 4, 6, 2]):
        c.rect(x+2+i*2, y+8-h//2, 1, h, '#f2cc60' if 3 <= i <= 6 else '#9198a1')
    x = cx[4]-13                                                        # Vispresso: a clip between trim handles
    c.rect(x, y, 26, 16, p['frame']); c.rect(x+1, y+1, 24, 6, '#3b5b8c'); c.rect(x+1, y+7, 24, 2, '#e8a65d'); c.rect(x+1, y+9, 24, 6, '#1f4068')
    c.rect(x+15, y+4, 4, 4, YEL)
    c.rect(x-1, y-1, 2, 18, RED); c.rect(x+25, y-1, 2, 18, RED)

def header(p):
    """Profile header: my room. Nameplate, a shelf with one object per project, a film poster, a window and the desk."""
    HH = 112; dark = p['wall'] == '#232a3b'
    c = Canvas(W, HH)
    c.rect(0, 0, W, HH, p['wall'])
    for x in range(0, W, 8): c.rect(x, 0, 1, HH, p['wall2'])
    # nameplate and tagline, top left like the project cards
    name = 'JINSU PARK'; tw = Canvas.text_w(name, 2)
    c.rect(8, 6, tw+10, 20, p['ink']); c.rect(10, 8, tw+6, 16, p['cream'])
    c.text(13, 9, name, p['ink'], 2)
    c.text(10, 31, 'WEB - IPHONE - MAC', p['hint'])
    # window, top right
    wx, wy, ww, wh = 160, 8, 50, 36
    c.rect(wx-2, wy-2, ww+4, wh+4, p['ink'])
    c.rect(wx, wy, ww, wh, '#0b1a3a' if dark else '#a9d6f5')
    if dark:
        for sx, sy_ in ((6, 5), (17, 12), (30, 4), (41, 9), (11, 25), (36, 22), (45, 29), (24, 30)): c.px(wx+sx, wy+sy_, '#c9d1d9')
        c.rect(wx+36, wy+12, 6, 6, '#f5f0d8'); c.rect(wx+38, wy+12, 4, 4, '#0b1a3a')        # crescent moon
    else:
        c.rect(wx+34, wy+6, 8, 8, '#f2cc60')                                              # sun
        c.rect(wx+6, wy+18, 16, 4, '#ffffff'); c.rect(wx+10, wy+15, 9, 3, '#ffffff')      # cloud
        c.rect(wx+28, wy+26, 14, 3, '#ffffff')
    c.rect(wx+ww//2-1, wy, 2, wh, p['ink']); c.rect(wx, wy+wh//2-1, ww, 2, p['ink'])
    c.rect(wx-4, wy+wh+2, ww+8, 2, p['wood2'])
    # shelf with one object per project
    sy = 66
    cx = [22, 52, 82, 112, 142]
    c.rect(6, sy, 152, 3, p['wood2']); c.rect(6, sy+3, 152, 1, p['wood'])
    for x in (16, 80, 146): c.rect(x, sy+4, 3, 4, p['wood'])
    shelf_objects(c, p, cx, sy)
    # floor
    fy = 98
    c.rect(0, fy, W, HH-fy, p['floor']); c.rect(0, fy, W, 1, p['floor2'])
    for x in range(0, W, 40): c.rect(x+6, fy+6, 30, 1, p['floor2'])
    # film poster leaning on the wall (the print from ReelTime's lobby)
    c.rect(14, 74, 26, 24, p['ink']); c.rect(15, 75, 24, 22, '#2456b8')
    c.text(18, 80, '132', '#f2cc60'); c.rect(18, 90, 14, 1, '#c9d1d9'); c.rect(18, 93, 9, 1, '#c9d1d9')
    # a gray cat sitting by the poster
    c.sprite(54, 74, CAT, {'G': '#8b93a1', 'D': '#5b6472', 'Y': '#f2cc60', 'N': '#f4a6b8', 'W': '#f5f0d8'}, 2)
    # desk
    dx, dy = 92, 84
    c.rect(dx, dy, 122, 3, p['wood2']); c.rect(dx+2, dy+3, 118, 2, p['wood'])
    c.rect(dx+6, dy+5, 3, 9, p['wood']); c.rect(dx+113, dy+5, 3, 9, p['wood'])
    # monitor with code
    mx, my, mw, mh = 166, 56, 42, 22
    c.rect(mx-2, my-2, mw+4, mh+4, p['frame']); c.rect(mx, my, mw, mh, '#0b0e14')
    code = [(0, 14, '#b083f0'), (4, 20, '#c9d1d9'), (4, 12, '#7ee787'), (8, 22, '#c9d1d9'), (8, 9, '#f2cc60'), (4, 16, '#7ee787'), (0, 6, '#b083f0')]
    for i, (ind, w, col) in enumerate(code): c.rect(mx+3+ind, my+3+i*3, w, 1, col)
    c.rect(mx+18, my+mh+2, 6, 3, p['frame']); c.rect(mx+12, my+mh+5, 18, 1, p['frame'])
    # trackpad, phone on a stand showing a countdown, mug
    c.rect(142, dy-2, 18, 2, p['metal2']); c.rect(142, dy-1, 18, 1, p['metal'])
    c.rect(124, dy-12, 9, 12, p['ink']); c.rect(125, dy-11, 7, 10, '#0b0e14')
    c.rect(127, dy-9, 3, 1, '#f4e9d4'); c.rect(127, dy-7, 3, 1, '#f4e9d4'); c.rect(126, dy-3, 5, 1, RED)
    c.rect(103, dy-8, 9, 8, p['ink']); c.rect(112, dy-6, 2, 4, p['ink']); c.rect(104, dy-7, 7, 7, '#f5f0d8'); c.rect(105, dy-6, 5, 1, '#6b4a32')
    return c, "Jinsu Park's room: a nameplate, a shelf holding one object for each project, a film poster, a gray cat, a window and a desk with a monitor, a trackpad and a phone"

if __name__ == '__main__':
    out = sys.argv[1]
    for name, fn in (('header', header), ('reeltime', reeltime), ('thumbstap', thumbstap), ('sobi', sobi), ('speakup', speakup), ('vispresso', vispresso)):
        for m in ('dark', 'light'):
            c, label = fn(PAL[m])
            open(os.path.join(out, f'{name}-{m}.svg'), 'w').write(c.svg(label))
