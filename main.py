from cmu_graphics import *

app.background = '#101827'
app.scene = 1
app.keys = 0
app.crate = False
app.vent = False
app.step = 0
app.escaped = False

bg = '#101827'
panel = '#1d2b40'
blue = '#345579'
cyan = '#7dd3fc'
gold = '#f6c65b'
white = '#e2e8f0'

key1 = Group(
    Circle(110, 205, 12, fill=gold),
    Rect(110, 201, 35, 8, fill=gold),
    Rect(134, 205, 8, 9, fill=gold)
)
crate = Group(
    Rect(75, 165, 100, 85, fill='#72563e'),
    Label('CRATE', 125, 208, fill=white, size=16)
)
c1 = Label('KEYS: 0/3', 330, 375, fill=cyan, size=14)
room1 = Group(
    Rect(0, 0, 400, 400, fill=bg),
    Rect(0, 0, 400, 75, fill=panel),
    Label('ALIEN SHIP', 200, 25, fill=cyan, size=22, bold=True),
    Label('CONTROL ROOM', 200, 52, fill=white, size=13),
    key1, crate,
    Rect(285, 135, 75, 175, fill=blue),
    Label('NEXT ROOM', 322, 115, fill=cyan, size=13),
    Label('CLICK THE CRATE TO GET THE KEY', 200, 335, fill=white, size=13),
    c1
)

b3 = Group(Rect(85, 220, 55, 55, fill=blue), Label('3', 112, 247, fill=white, size=22))
