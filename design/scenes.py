import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from px import Canvas, FONT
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

U = 4
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
def R(x, y, w, h, col, extra=''):
    return f'<rect x="{x*U}" y="{y*U}" width="{w*U}" height="{h*U}" fill="{col}" {extra}/>'
def esc(t):
    return t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&quot;')
def clip(t, n):
    """Cut to n columns, counting wide (CJK) characters as two."""
    out, w = '', 0
    for ch in t:
        cw = 2 if ord(ch) > 0x2E7F else 1
        if w + cw > n: return out.rstrip() + '…'
        out += ch; w += cw
    return out
BLINK = '@keyframes blink{0%,49%{opacity:1}50%,100%{opacity:0}}'
PULSE = '@keyframes pulse{0%,100%{opacity:0}50%{opacity:1}}'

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
    t = '1:24:55'; tx0 = sx+(sw-Canvas.text_w(t, 2))//2
    c.text(tx0, sy+7, '1:  :  ', '#f4e9d4', 2)                         # the four moving digits are drawn in the overlay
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
    ov = R(sx+3, sy+3, 2, 2, '#0b0e14', 'style="opacity:0;animation:blink 2s steps(1) infinite"')
    # the countdown really counts: 1:24:55 down to 1:15:00, then it starts over
    def digit(pos, ch, style):
        g = ''.join(R(tx0+pos*12+i*2, sy+7+j*2, 2, 2, '#f4e9d4') for j, row in enumerate(FONT[ch]) for i, b in enumerate(row) if b == '1')
        return f'<g style="{style}">{g}</g>'
    def wheel(pos, seq, period, lead):
        n = len(seq); step = period/n
        return ''.join(digit(pos, ch, f"opacity:{1 if k == 0 else 0};animation:d{n} {period}s linear {k*step-lead:g}s infinite") for k, ch in enumerate(seq))
    ov += wheel(6, '5432109876', 10, 0)        # seconds
    ov += wheel(5, '543210', 60, 4)            # tens of seconds: 55 -> 49 after six seconds
    ov += wheel(3, '4321098765', 600, 4)       # minutes
    ov += digit(2, '2', 'animation:m2 600s linear infinite') + digit(2, '1', 'opacity:0;animation:m1 600s linear infinite')
    count_css = ('@keyframes d10{0%,9.99%{opacity:1}10%,100%{opacity:0}}@keyframes d6{0%,16.66%{opacity:1}16.67%,100%{opacity:0}}'
                 '@keyframes m2{0%,49.33%{opacity:1}49.34%,100%{opacity:0}}@keyframes m1{0%,49.33%{opacity:0}49.34%,100%{opacity:1}}')
    ov += R(76, 49, 12, 11, '#fff3b0', 'style="opacity:0;animation:pulse 3s ease-in-out infinite"')
    ov += ''.join(R(bx+31+i*3, by+1, 2, 2, '#f4e9d4', f'style="opacity:0;animation:pulse 6s steps(1) {i}s infinite"') for i in range(3))
    return c, 'ReelTime: a cinema screen counting down a focus session, a torn ticket and a row of seats with one lit', ov, BLINK + PULSE + count_css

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
    css = '@keyframes tap{0%,12%{opacity:0}13%,20%{opacity:1}21%,45%{opacity:0}46%,100%{opacity:1}}@keyframes pick{0%,45%{opacity:0}50%,90%{opacity:1}100%{opacity:0}}'
    ov = R(38, 38, 24, 8, p['metal2'], 'style="opacity:0;animation:tap 3s steps(1) infinite"')
    ov += R(gx+34, gy+14, 8, 7, '#ffffff', 'style="animation:pick 3s linear infinite"') + R(gx+35, gy+15, 6, 5, '#4f8cff')
    return c, 'Thumbstap: a thumb contact on a trackpad opens a floating grid of apps', ov, css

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
    css = '@keyframes gavel{0%,70%{transform:translateY(0)}78%{transform:translateY(8px)}86%{transform:translateY(0)}92%{transform:translateY(8px)}100%{transform:translateY(0)}}'
    ov = '<g style="animation:gavel 4s ease-in infinite">' + R(186, 28, 12, 6, p['wood2']) + R(185, 29, 1, 4, YEL) + R(198, 29, 1, 4, YEL) + R(191, 34, 2, 8, p['wood2']) + '</g>'
    return c, 'Sobi Tribunal: a pig judge at the bench with a gavel, a receipt as evidence and a sealed verdict', ov, css

def speakup(p):
    c, _ = base(p, 'SPEAKUP')
    floor(c, p)
    # replay viewer
    vx, vy, vw, vh = 150, 7, 62, 32
    monitor(c, p, vx, vy, vw, vh)
    for i in range(7): c.rect(vx+26+i, vy+8+i if i < 4 else vy+8+i, 1, 13-2*i if i < 7 else 1, '#f4e9d4') if 13-2*i > 0 else None
    c.rect(vx+6, vy+26, vw-12, 2, '#b083f0')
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
    css = PULSE + '@keyframes knob{from{transform:translateX(0)}to{transform:translateX(184px)}}'
    ov = R(vx+6, vy+25, 2, 4, '#f4e9d4', 'style="animation:knob 8s linear infinite"')
    ov += R(45, 31, 27, 25, '#f2cc60', 'style="opacity:0;animation:pulse 2s ease-in-out infinite" fill-opacity="0.18"')
    return c, 'SpeakUp: a speech waveform with one stretch marked, linked to a coaching note and a replay viewer', ov, css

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
    for i in range(0, tw_, 8): c.rect(tx+i, ty+th+1, 1, 2 if i % 40 else 3, p['metal'])
    c.text(10, 30, 'IN 00:31', p['hint']); c.text(62, 30, 'OUT 00:58', p['hint'])
    css = '@keyframes play{from{transform:translateX(0)}to{transform:translateX(264px)}}'
    ov = '<g style="animation:play 6s linear infinite">' + R(sx0+1, ty-2, 1, th+4, '#ffffff') + R(sx0-1, ty-3, 5, 2, '#ffffff') + '</g>'
    return c, 'Vispresso: a source preview above a timeline with a selected clip, in and out handles and a playhead', ov, css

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

CAT = ["G.....G.....",
       "GG...GG.....",
       "GGGGGGG.....",
       "GYGGGYG.....",
       "GGGNGGG.....",
       ".GGGGG......",
       ".GDGDG......",
       "GGWWWGG.....",
       "GGWWWGG.....",
       "GGWWWGG.....",
       "GGGGGGG.....",
       "GGGGGGGG...."]
CATG = '#8b93a1'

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

WEATHER_WORD = {'clear': 'clear', 'cloudy': 'cloudy', 'rain': 'raining', 'snow': 'snowing'}
def header(p, d):
    """My room. The monitor scrolls recent public commits, the window shows the weather in Seoul,
    and the desk holds a book for each language I use most."""
    HH = 112; dark = p['wall'] == '#232a3b'; wx_ = d.get('weather', 'clear')
    c = Canvas(W, HH)
    c.rect(0, 0, W, HH, p['wall'])
    for x in range(0, W, 8): c.rect(x, 0, 1, HH, p['wall2'])
    name = (d.get('name') or 'Jinsu Park').upper(); tw = Canvas.text_w(name, 2)
    c.rect(8, 6, tw+10, 20, p['ink']); c.rect(10, 8, tw+6, 16, p['cream'])
    c.text(13, 9, name, p['ink'], 2)
    c.text(10, 31, 'WEB - IPHONE - MAC', p['hint'])
    # window
    wx, wy, ww, wh = 160, 8, 50, 36
    sky = {'clear': '#0b1a3a', 'cloudy': '#161d33', 'rain': '#141a2c', 'snow': '#1c2440'}[wx_] if dark else \
          {'clear': '#a9d6f5', 'cloudy': '#c3d3e0', 'rain': '#aab6c2', 'snow': '#d5dde5'}[wx_]
    c.rect(wx-2, wy-2, ww+4, wh+4, p['ink']); c.rect(wx, wy, ww, wh, sky)
    c.rect(wx-4, wy+wh+2, ww+8, 2, p['wood2'])
    css = BLINK + PULSE + ('@keyframes drift{from{transform:translateX(-80px)}to{transform:translateX(220px)}}'
          '@keyframes fall{from{transform:translateY(-16px)}to{transform:translateY(160px)}}'
          '@keyframes scroll{from{transform:translateY(0)}to{transform:translateY(var(--h))}}'
          '@keyframes tail{0%,60%{transform:translateY(0)}70%,90%{transform:translateY(-8px)}100%{transform:translateY(0)}}'
          '@keyframes eye{0%,94%{opacity:0}95%,100%{opacity:1}}')
    ov = f'<clipPath id="win"><rect x="{wx*U}" y="{wy*U}" width="{ww*U}" height="{wh*U}"/></clipPath><g clip-path="url(#win)">'
    if dark and wx_ in ('clear', 'cloudy'):
        for i, (sx, sy_) in enumerate(((6, 5), (17, 12), (30, 4), (41, 9), (11, 25), (36, 22), (45, 29), (24, 30))):
            ov += R(wx+sx, wy+sy_, 1, 1, '#c9d1d9', f'style="animation:pulse {3+i%3}s ease-in-out {i*0.4}s infinite"')
    if wx_ == 'clear':
        ov += (R(wx+36, wy+10, 6, 6, '#f5f0d8') + R(wx+38, wy+10, 4, 4, sky)) if dark else R(wx+34, wy+6, 8, 8, '#f2cc60')
    if wx_ != 'clear' or not dark:
        cc = '#3b4252' if dark else '#ffffff'
        n = 1 if wx_ == 'clear' else 3
        for i in range(n):
            y0 = wy + 6 + i*9
            ov += (f'<g style="animation:drift {26+i*7}s linear {-i*9}s infinite">' + R(wx, y0+2, 16, 4, cc) + R(wx+4, y0, 9, 3, cc) + '</g>')
    if wx_ in ('rain', 'snow'):
        for i in range(10):
            col, w_, h_, dur = ('#79c0ff', 1, 3, 0.9) if wx_ == 'rain' else ('#ffffff', 1, 1, 4.0)
            ov += R(wx+3+i*5, wy, w_, h_, col, f'style="animation:fall {dur+(i%3)*0.3}s linear {-(i*0.37)%dur:.2f}s infinite"')
    ov += '</g>' + R(wx+ww//2-1, wy, 2, wh, p['ink']) + R(wx, wy+wh//2-1, ww, 2, p['ink'])
    # shelf with one object per project
    sy = 66; cx = [20, 48, 76, 104, 132]
    c.rect(4, sy, 144, 3, p['wood2']); c.rect(4, sy+3, 144, 1, p['wood'])
    for x in (12, 74, 138): c.rect(x, sy+4, 3, 4, p['wood'])
    shelf_objects(c, p, cx, sy)
    # floor
    fy = 98
    c.rect(0, fy, W, HH-fy, p['floor']); c.rect(0, fy, W, 1, p['floor2'])
    for x in range(0, W, 40): c.rect(x+6, fy+6, 30, 1, p['floor2'])
    # film poster (the print from ReelTime's lobby)
    c.rect(14, 74, 26, 24, p['ink']); c.rect(15, 75, 24, 22, '#2456b8')
    c.text(18, 80, '132', '#f2cc60'); c.rect(18, 90, 14, 1, '#c9d1d9'); c.rect(18, 93, 9, 1, '#c9d1d9')
    # cat: blinks, tail flicks
    c.sprite(52, 74, CAT, {'G': CATG, 'D': '#5b6472', 'Y': '#f2cc60', 'N': '#f4a6b8', 'W': '#f5f0d8'}, 2)
    ov += R(54, 80, 2, 2, CATG, 'style="opacity:0;animation:eye 5s steps(1) infinite"') + R(62, 80, 2, 2, CATG, 'style="opacity:0;animation:eye 5s steps(1) infinite"')
    ov += '<g style="animation:tail 3s steps(1) infinite">' + R(72, 90, 2, 6, CATG) + R(68, 94, 4, 2, CATG) + '</g>' + R(68, 96, 6, 2, CATG)
    # desk
    dx, dy = 84, 84
    c.rect(dx, dy, 132, 3, p['wood2']); c.rect(dx+2, dy+3, 128, 2, p['wood'])
    c.rect(dx+6, dy+5, 3, 9, p['wood']); c.rect(dx+123, dy+5, 3, 9, p['wood'])
    # a book for each of the languages I use most
    bx = 88
    for i, (lang, col) in enumerate(d.get('languages', [])[:5]):
        h = (13, 11, 12, 10, 12)[i]
        c.rect(bx, dy-h, 4, h, col); c.rect(bx, dy-h+2, 4, 1, '#f5f0d8'); c.rect(bx+3, dy-h, 1, h, p['ink']); bx += 4
    c.rect(bx, dy-6, 2, 6, p['ink'])
    # mug, phone with a countdown, trackpad
    c.rect(113, dy-8, 9, 8, p['ink']); c.rect(122, dy-6, 2, 4, p['ink']); c.rect(114, dy-7, 7, 7, '#f5f0d8'); c.rect(115, dy-6, 5, 1, '#6b4a32')
    c.rect(128, dy-12, 9, 12, p['ink']); c.rect(129, dy-11, 7, 10, '#0b0e14')
    c.rect(131, dy-9, 3, 1, '#f4e9d4'); c.rect(131, dy-7, 3, 1, '#f4e9d4')
    ov += R(130, dy-3, 5, 1, RED, 'style="animation:blink 2s steps(1) infinite"')
    c.rect(139, dy-2, 10, 2, p['metal2']); c.rect(139, dy-1, 10, 1, p['metal'])
    # monitor scrolling recent commits
    mx, my, mw, mh = 152, 53, 58, 27
    c.rect(mx-2, my-2, mw+4, mh+4, p['frame']); c.rect(mx, my, mw, mh, '#0b0e14')
    c.rect(mx+26, my+mh+2, 6, 3, p['frame'])
    X, Y, WD, HT = mx*U+8, my*U, mw*U, mh*U
    lines = d.get('commits') or [('profile', 'no recent public commits')]
    LH = 13
    ov += f'<text x="{X}" y="{Y+15}" font-family="{MONO}" font-size="10" fill="#9198a1">$ git log --oneline</text>'
    ov += f'<clipPath id="scr"><rect x="{mx*U}" y="{Y+20}" width="{WD}" height="{HT-24}"/></clipPath><g clip-path="url(#scr)">'
    ov += f'<g style="--h:-{len(lines)*LH}px;animation:scroll {max(8, len(lines)*2.2):.0f}s linear infinite">'
    for k, (repo, msg) in enumerate(lines + lines):
        t = clip(f'{repo}: {msg}', 35)
        r, _, m = t.partition(': ')
        ov += (f'<text x="{X}" y="{Y+31+k*LH}" font-family="{MONO}" font-size="10" fill="#7ee787">'
               f'<tspan fill="#f4e9d4">{esc(r)}</tspan>{esc(": " + m) if m else ""}</text>')
    ov += '</g></g>'
    label = (f"{d.get('name') or 'Jinsu Park'}'s room in pixels. The monitor scrolls recent commits, the window shows that it is "
             f"{WEATHER_WORD[wx_]} in Seoul, the shelf holds one object for each project, and a gray cat sits by a film poster.")
    return c, label, ov, css

def about(p, d):
    c = Canvas(W, 34)
    c.rect(0, 0, W, 34, p['wall2']); c.rect(0, 0, W, 1, p['line']); c.rect(0, 33, W, 1, p['line'])
    c.text(8, 6, '> ABOUT', p['hint'])
    fg = p['cream'] if p['wall'] == '#232a3b' else p['ink']
    bio = d.get('bio') or ''
    words, rows, cur = bio.split(), [], ''
    for w in words:
        if len(cur) + len(w) + 1 > 78: rows.append(cur); cur = w
        else: cur = (cur + ' ' + w).strip()
    rows.append(cur)
    ov = ''.join(f'<text x="32" y="{74+i*20}" font-family="{MONO}" font-size="14" fill="{fg}">{esc(r)}</text>' for i, r in enumerate(rows[:2]))
    meta = '  ·  '.join(x for x in (d.get('location'), d.get('company'), f"{d.get('followers', 0)} followers", f"{d.get('repos', 0)} repositories") if x)
    ov += f'<text x="32" y="{74+len(rows[:2])*20+4}" font-family="{MONO}" font-size="11" fill="{p["metal"]}">{esc(meta)}</text>'
    ov += R(c.text_w('> ABOUT')+10, 6, 3, 7, p['hint'], 'style="animation:blink 1.2s steps(1) infinite"')
    return c, f"About {d.get('name') or 'Jinsu Park'}: {bio}", ov, BLINK

def stats(p, d):
    HH = 32; c = Canvas(W, HH)
    c.rect(0, 0, W, HH, p['wall'])
    fg = p['cream'] if p['wall'] == '#232a3b' else p['ink']
    items = [('COMMITS', str(d.get('commits_year', 0))), ('PULL REQ', str(d.get('prs', 0))),
             ('REPOS', str(d.get('repos', 0))), ('CONTRIBS', str(d.get('year_total', 0)))]
    for i, (k, v) in enumerate(items):
        x = 2 + i*54
        c.rect(x, 2, 52, HH-4, p['wall2']); c.rect(x, 2, 52, 1, p['line']); c.rect(x, HH-3, 52, 1, p['line'])
        c.text(x+4, 5, v, fg, 2); c.text(x+4, 21, k, p['metal'])
    return c, f"Commits this year {items[0][1]}, pull requests {items[1][1]}, public repositories {items[2][1]}, contributions this year {items[3][1]}", '', ''

def activity(p, d):
    HH = 62; c = Canvas(W, HH)
    c.rect(0, 0, W, HH, p['wall2']); c.rect(0, 0, W, 1, p['line']); c.rect(0, HH-1, W, 1, p['line'])
    c.text(8, 6, '> ACTIVITY', p['hint'])
    dark = p['wall'] == '#232a3b'; fg = p['cream'] if dark else p['ink']
    lv = ['#2a3246', '#0e4429', '#006d32', '#26a641', '#39d353'] if dark else ['#d3c6ae', '#9be9a8', '#40c463', '#30a14e', '#216e39']
    weeks = d.get('weeks', [])[-26:]
    ov = ''
    for i, wk in enumerate(weeks):
        for j, n in enumerate(wk):
            if n is None: continue
            L = 0 if n == 0 else 1 if n < 3 else 2 if n < 6 else 3 if n < 10 else 4
            c.rect(8+i*5, 19+j*5, 4, 4, lv[L])
    if weeks:
        i, j = len(weeks)-1, max(k for k, n in enumerate(weeks[-1]) if n is not None)
        ov += R(8+i*5, 19+j*5, 4, 4, '#f2cc60', 'style="opacity:0;animation:pulse 2s ease-in-out infinite"')
    def unit(n): return f"{n} DAY" + ('' if n == 1 else 'S')
    for k, (lab, val) in enumerate((('STREAK', unit(d.get('streak', 0))), ('BEST', unit(d.get('best_streak', 0))), ('THIS YEAR', str(d.get('year_total', 0))))):
        y = 7 + k*18
        c.text(150, y, lab, p['metal']); c.text(150, y+9, val, fg)
    return c, (f"The last {len(weeks)} weeks of contributions. Current streak {d.get('streak', 0)} days, best {d.get('best_streak', 0)} days, "
               f"{d.get('year_total', 0)} contributions this year."), ov, PULSE

def _inner(svg):
    """Split a rendered SVG into its opening tag and its contents."""
    k = svg.index('>') + 1
    return svg[:k], svg[k:svg.rindex('</svg>')]

def themed(dark_svg, light_svg):
    """One file for both themes: the image itself follows prefers-color-scheme, so it can sit inside a link
    (GitHub strips <picture> sources that are wrapped in <a>)."""
    head, dark = _inner(dark_svg); _, light = _inner(light_svg)
    for i in ('r', 'win', 'scr'):
        light = light.replace(f'id="{i}"', f'id="{i}L"').replace(f'url(#{i})', f'url(#{i}L)')
    css = '<style>.tl{display:none}@media (prefers-color-scheme: light){.td{display:none}.tl{display:inline}}</style>'
    return f'{head}{css}<g class="td">{dark}</g><g class="tl">{light}</g></svg>'

def render_all(out, d):
    jobs = [(n, lambda p, f=f: f(p, d)) for n, f in (('header', header), ('about', about), ('stats', stats), ('activity', activity))]
    jobs += [(n, f) for n, f in (('reeltime', reeltime), ('thumbstap', thumbstap), ('sobi', sobi), ('speakup', speakup), ('vispresso', vispresso))]
    for name, fn in jobs:
        both = []
        for m in ('dark', 'light'):
            c, label, ov, css = fn(PAL[m])
            both.append(c.svg(esc(label), overlay=ov, css=css))
        open(os.path.join(out, f'{name}.svg'), 'w').write(themed(*both))
