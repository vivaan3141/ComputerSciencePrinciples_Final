from pyscript import document
from pyodide.ffi import create_proxy

c = document.getElementById("game")
g = c.getContext("2d")
msg = document.getElementById("msg")

blue = "#2684ff"
purple = "#803bca"
green = "#25c85a"
yellow = "#ffff00"
dark = "#222222"
white = "#ffffff"

room = 1
keys = 0
crate = False
panel = False
vent = False
won = False
seq = []

def rect(x, y, w, h, color):
    g.fillStyle = color
    g.fillRect(x, y, w, h)

def circle(x, y, r, color):
    g.beginPath()
    g.arc(x, y, r, 0, 6.2832)
    g.fillStyle = color
    g.fill()

def text(s, x, y, size, color):
    g.fillStyle = color
    g.font = f"bold {size}px Arial"
    g.textAlign = "center"
    g.textBaseline = "middle"
    g.fillText(s, x, y)

def key(x, y):
    circle(x, y, 15, yellow)
    circle(x, y, 6, blue)
    rect(x + 10, y - 4, 30, 8, yellow)
    rect(x + 27, y, 7, 12, yellow)
    rect(x + 36, y, 6, 10, yellow)

def door(x, y, label):
    rect(x, y, 125, 245, purple)
    rect(x + 10, y + 10, 105, 225, green)
    text(label, x + 62, y + 120, 16, dark)

def draw():
    rect(0, 0, 600, 600, blue)
    rect(0, 0, 600, 85, purple)

    names = ["CARGO BAY", "CONTROL ROOM", "ESCAPE POD"]
    text(f"ROOM {room} - {names[room - 1]}",
         300, 42, 25, white)

    if won:
        text("YOU ESCAPED!", 300, 210, 38, yellow)
        rect(205, 265, 190, 145, green)
        circle(300, 305, 30, purple)
        text("ESCAPE POD", 300, 375, 20, dark)
        text("MISSION COMPLETE", 300, 475, 22, white)
        return

    if room == 1:
        rect(55, 230, 180, 150, purple)
        rect(65, 240, 160, 12, green)
        rect(65, 358, 160, 12, green)
        text("CRATE", 145, 300, 22, white)

        if crate and keys == 0:
            key(145, 205)

        door(410, 145, "DOOR")
        text("CLICK THE CRATE", 300, 455, 19, white)

    elif room == 2:
        rect(55, 150, 260, 255, purple)
        text("KEYPAD", 185, 175, 20, white)

        for i in range(3):
            x = 80 + i * 75
            rect(x, 215, 60, 65, green)
            text(str(i + 1), x + 30, 247, 25, dark)

        rect(155, 300, 60, 65, green)
        text("4", 185, 332, 25, dark)
        text("CODE: 3-1-4", 185, 390, 15, white)

        door(410, 145, "DOOR")

        if panel and keys == 1:
            key(190, 435)

    elif room == 3:
        rect(55, 180, 210, 170, purple)
        text("VENT", 160, 205, 20, white)

        for i in range(4):
            rect(80, 230 + i * 25, 160, 12, green)

        if vent and keys == 2:
            key(140, 375)

        door(395, 145, "ESCAPE")
        text("OPEN THE VENT", 300, 455, 19, white)

    text(f"KEYS: {keys}/3", 510, 565, 20, yellow)

def click(e):
    global room, keys, crate, panel, vent, won, seq

    if won:
        return

    b = c.getBoundingClientRect()
    x = (e.clientX - b.left - c.clientLeft) * 600 / c.clientWidth
    y = (e.clientY - b.top - c.clientTop) * 600 / c.clientHeight

    if room == 1:
        if 55 <= x <= 235 and 185 <= y <= 380:
            if not crate:
                crate = True
                msg.innerText = "KEY FOUND! CLICK THE YELLOW KEY."
            elif keys == 0:
                keys = 1
                msg.innerText = "DOOR UNLOCKED!"
        elif 410 <= x <= 535 and 145 <= y <= 390:
            if keys >= 1:
                room = 2
                msg.innerText = "ENTER THE CODE."
            else:
                msg.innerText = "FIND THE KEY FIRST."

    elif room == 2:
        n = 0

        if 215 <= y <= 280:
            for i in range(3):
                if 80 + i * 75 <= x <= 140 + i * 75:
                    n = i + 1

        if 155 <= x <= 215 and 300 <= y <= 365:
            n = 4

        if n and not panel:
            seq.append(n)
            if seq == [3, 1, 4]:
                panel = True
                msg.innerText = "CODE CORRECT! CLICK THE KEY."
            elif seq != [3, 1, 4][:len(seq)]:
                seq = []
                msg.innerText = "WRONG CODE. TRY AGAIN."
            else:
                msg.innerText = "CODE: " + "-".join(map(str, seq))

        if panel and keys == 1 and 130 <= x <= 250 and 410 <= y <= 455:
            keys = 2
            msg.innerText = "SECOND KEY FOUND!"

        if 410 <= x <= 535 and 145 <= y <= 390:
            if keys == 2:
                room = 3
                msg.innerText = "CHECK THE VENT."
            else:
                msg.innerText = "UNLOCK THE KEYPAD FIRST."

    elif room == 3:
        if 55 <= x <= 265 and 180 <= y <= 350:
            vent = True
            msg.innerText = "CLICK THE LAST KEY."

        if vent and keys == 2 and 130 <= x <= 250 and 350 <= y <= 405:
            keys = 3
            msg.innerText = "ALL KEYS FOUND! CLICK THE POD."

        if 395 <= x <= 520 and 145 <= y <= 390:
            if keys == 3:
                won = True
                msg.innerText = "ESCAPED!"
            else:
                msg.innerText = "YOU NEED ALL THREE KEYS."

    draw()

def reset(e):
    global room, keys, crate, panel, vent, won, seq
    room = 1
    keys = 0
    crate = False
    panel = False
    vent = False
    won = False
    seq = []
    msg.innerText = "CLICK THE CRATE."
    draw()

click_fn = create_proxy(click)
reset_fn = create_proxy(reset)

c.addEventListener("click", click_fn)
document.getElementById("restart").addEventListener("click", reset_fn)

msg.innerText = "CLICK THE CRATE."
draw()
