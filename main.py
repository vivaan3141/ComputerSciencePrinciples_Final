from js import document
from pyodide.ffi import create_proxy

canvas = document.getElementById("game")
ctx = canvas.getContext("2d")
status = document.getElementById("status")

room = 1
keys = 0
crate_open = False
key1_taken = False
vent_open = False
key3_taken = False
step = 0
escaped = False


def rect(x, y, w, h, color):
    ctx.fillStyle = color
    ctx.fillRect(x, y, w, h)


def text(value, x, y, size=14, color="#333", bold=False):
    ctx.fillStyle = color
    ctx.font = ("bold " if bold else "") + str(size) + "px Arial"
    ctx.textAlign = "center"
    ctx.textBaseline = "middle"
    ctx.fillText(value, x, y)


def key_shape(x, y):
    ctx.fillStyle = "#f2c94c"
    ctx.beginPath()
    ctx.arc(x, y, 12, 0, 6.28318)
    ctx.fill()
    rect(x, y - 4, 35, 8, "#f2c94c")


def draw():
    ctx.clearRect(0, 0, 400, 400)

    if room == 1:
        rect(0, 0, 400, 400, "#f0f8ff")
        rect(0, 0, 400, 75, "#f5deb3")
        text("alien ship - control room", 200, 35, 18)
        if not crate_open:
            rect(75, 165, 100, 85, "#deb887")
            text("crate", 125, 210, 16)
        elif not key1_taken:
            key_shape(115, 205)
        rect(285, 135, 75, 175, "#b0c4de")
        text("next room", 322, 115, 13)
        text("click the crate and get the key", 200, 335, 14)
        text("keys: " + str(keys) + "/3", 330, 370, 14)

    elif room == 2:
        rect(0, 0, 400, 400, "#f0fff0")
        rect(0, 0, 400, 75, "#f5deb3")
        text("room 2 - security", 200, 35, 18)
        rect(65, 105, 270, 85, "#b0c4de")
        text("clue: first 3 digits of pi", 200, 165, 14)
        text("click 3, then 1, then 4", 200, 140, 15)
        for x, number in [(112, "3"), (199, "1"), (286, "4")]:
            rect(x - 27, 220, 55, 55, "#ffffe0")
            text(number, x, 247, 22)
        if step == 3:
            key_shape(200, 315)
        rect(285, 20, 75, 45, "#b0c4de")
        text("next room", 322, 42, 12)
        text("find the key after the code", 200, 335, 14)
        text("keys: " + str(keys) + "/3", 330, 370, 14)

    elif room == 3:
        rect(0, 0, 400, 400, "#fff0f5")
        rect(0, 0, 400, 75, "#f5deb3")
        text("room 3 - escape pod", 200, 35, 18)
        if not vent_open:
            rect(55, 165, 105, 85, "#d3d3d3")
            text("vent", 107, 210, 16)
        elif not key3_taken:
            key_shape(105, 205)
        rect(245, 130, 100, 180, "#add8e6")
        text("escape pod", 295, 220, 17)
        text("open the vent and get the last key", 200, 335, 14)
        text("keys: " + str(keys) + "/3", 330, 370, 14)

        if escaped:
            rect(55, 80, 290, 55, "#e4f3df")
            text("you escaped!", 200, 108, 28, "#238636", True)

    status.innerText = "keys: " + str(keys) + "/3"


def click(event):
    global room, keys, crate_open, key1_taken, vent_open, key3_taken, step, escaped

    bounds = canvas.getBoundingClientRect()
    x = (event.clientX - bounds.left) * 400 / bounds.width
    y = (event.clientY - bounds.top) * 400 / bounds.height

    if escaped:
        return

    if room == 1:
        if not crate_open and 75 <= x <= 175 and 165 <= y <= 250:
            crate_open = True
        elif crate_open and not key1_taken and 95 <= x <= 150 and 185 <= y <= 225:
            key1_taken = True
            keys += 1
        elif 285 <= x <= 360 and 135 <= y <= 310 and keys == 1:
            room = 2

    elif room == 2:
        if 85 <= x <= 140 and 220 <= y <= 275 and step == 0:
            step = 1
        elif 172 <= x <= 227 and 220 <= y <= 275 and step == 1:
            step = 2
        elif 259 <= x <= 314 and 220 <= y <= 275 and step == 2:
            step = 3
        elif step == 3 and 185 <= x <= 240 and 295 <= y <= 335:
            keys += 1
            step = 4
        elif 285 <= x <= 360 and 20 <= y <= 65 and keys == 2:
            room = 3

    elif room == 3:
        if not vent_open and 55 <= x <= 160 and 165 <= y <= 250:
            vent_open = True
        elif vent_open and not key3_taken and 90 <= x <= 145 and 185 <= y <= 225:
            key3_taken = True
            keys += 1
        elif keys == 3 and 245 <= x <= 345 and 130 <= y <= 310:
            escaped = True

    draw()


canvas.addEventListener("click", create_proxy(click))
draw()
status.innerText = "keys: 0/3"
