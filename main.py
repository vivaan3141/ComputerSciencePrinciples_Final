from js import document
from pyodide.ffi import create_proxy

c = document.getElementById('game')
g = c.getContext('2d')
s = document.getElementById('status')
bg = '#101827'
panel = '#1d2b40'
blue = '#345579'
cyan = '#7dd3fc'
gold = '#f6c65b'
white = '#e2e8f0'
room = 1
keys = 0
crate = False
vent = False
step = 0
won = False

def box(x,y,w,h,col):
    g.fillStyle = col
    g.fillRect(x,y,w,h)

def txt(t,x,y,n,col):
    g.fillStyle = col
    g.font = f'bold {n}px Arial'
    g.textAlign = 'center'
    g.textBaseline = 'middle'
    g.fillText(t,x,y)

def dot(x,y,r,col):
    g.fillStyle = col
    g.beginPath()
    g.arc(x,y,r,0,6.2832)
    g.fill()

def key(x,y):
    dot(x,y,12,gold)
    dot(x,y,5,bg)
    box(x+10,y-4,29,8,gold)
    box(x+28,y,8,10,gold)

def draw():
    box(0,0,400,400,bg)
    box(0,0,400,75,panel)
    if room == 1:
        txt('ALIEN SHIP',200,25,22,cyan)
        txt('CONTROL ROOM',200,52,13,white)
        box(285,135,75,175,blue)
        txt('NEXT ROOM',322,115,13,cyan)
        if not crate:
            box(75,165,100,85,'#72563e')
            txt('CRATE',125,208,16,white)
        elif keys == 0:
            key(110,205)
        txt('CLICK THE CRATE TO GET THE KEY',200,335,13,white)
    elif room == 2:
        txt('ROOM 2 - SECURITY',150,35,18,cyan)
        box(285,20,75,45,blue)
        txt('NEXT ROOM',322,42,12,white)
        box(65,105,270,85,panel)
        txt('CLICK 3, THEN 1, THEN 4',200,137,15,white)
        txt('CLUE: FIRST 3 DIGITS OF PI',200,165,14,cyan)
        for x,n in [(85,3),(172,1),(259,4)]:
            box(x,220,55,55,blue)
            txt(str(n),x+27,247,22,white)
        if step == 3 and keys == 1:
            key(195,310)
        txt('GET THE KEY AFTER THE CODE',200,345,13,white)
    else:
        txt('ROOM 3 - ESCAPE POD',200,35,18,cyan)
        box(245,130,100,180,blue)
        txt('ESCAPE POD',295,220,14,white)
        if not vent:
            box(55,165,105,85,blue)
            txt('VENT',107,210,16,white)
        elif keys < 3:
            key(100,205)
        txt('OPEN THE VENT AND GET THE LAST KEY',200,335,12,white)
        if won:
            txt('YOU ESCAPED!',200,100,24,gold)
    txt(f'KEYS: {keys}/3',330,375,14,cyan)
    s.textContent = 'ESCAPED!' if won else f'ROOM {room}/3'

def click(e):
    global room, keys, crate, vent, step, won
    r = c.getBoundingClientRect()
    x = (e.clientX-r.left)*400/r.width
    y = (e.clientY-r.top)*400/r.height
    if won:
        return
    if room == 1:
        if not crate and 75 <= x <= 175 and 165 <= y <= 250:
            crate = True
        elif crate and keys == 0 and 95 <= x <= 155 and 185 <= y <= 220:
            keys = 1
        elif keys == 1 and 285 <= x <= 360 and 135 <= y <= 310:
            room = 2
    elif room == 2:
        if 220 <= y <= 275 and step < 3:
            for left,n in [(85,3),(172,1),(259,4)]:
                if left <= x <= left+55:
                    if n == [3,1,4][step]:
                        step += 1
                    else:
                        step = 1 if n == 3 else 0
                    break
        elif step == 3 and keys == 1 and 180 <= x <= 235 and 295 <= y <= 325:
            keys = 2
        elif keys == 2 and 285 <= x <= 360 and 20 <= y <= 65:
            room = 3
    else:
        if not vent and 55 <= x <= 160 and 165 <= y <= 250:
            vent = True
        elif vent and keys == 2 and 85 <= x <= 145 and 185 <= y <= 220:
            keys = 3
        elif keys == 3 and 245 <= x <= 345 and 130 <= y <= 310:
            won = True
    draw()

def reset(e):
    global room, keys, crate, vent, step, won
    room = 1
    keys = 0
    crate = False
    vent = False
    step = 0
    won = False
    draw()

click_fn = create_proxy(click)
reset_fn = create_proxy(reset)
c.addEventListener('click',click_fn)
document.getElementById('reset').addEventListener('click',reset_fn)
draw()
