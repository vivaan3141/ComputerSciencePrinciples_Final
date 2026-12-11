
from cmu_graphics import *




app.scene = 1
app.keys = 0
app.crate = False
app.vent = False
app.step = 0
app.escaped = False

key1 = Group(
    Circle(115, 205, 12, fill='gold'),
    Rect(115, 201, 35, 8, fill='gold')
)



crate = Group(
    Rect(75, 165, 100, 85, fill='burlywood'),
    Label('crate', 125, 210, size=16)
)





count1 = Label('keys: 0/3', 330, 370, size=14)

room1 = Group(
    Rect(0, 0, 400, 400, fill='aliceBlue'),
    Rect(0, 0, 400, 75, fill='wheat'),
    Label('alien ship - control room', 200, 35, size=18),
    key1,
    crate,
    Rect(285, 135, 75, 175, fill='lightSteelBlue'),
    Label('next room', 322, 115, size=13),
    Label('click the crate and get the key', 200, 335, size=14),
    count1
)




b3 = Group(
    Rect(85, 220, 55, 55, fill='lightYellow'),
    Label('3', 112, 247, size=22)
)

b1 = Group(
    Rect(172, 220, 55, 55, fill='lightYellow'),
    Label('1', 199, 247, size=22)
)









b4 = Group(
    Rect(259, 220, 55, 55, fill='lightYellow'),
    Label('4', 286, 247, size=22)
)

key2 = Group(
    Circle(200, 315, 12, fill='gold'),
    Rect(200, 311, 35, 8, fill='gold')
)
key2.visible = False

count2 = Label('keys: 1/3', 330, 370, size=14)





room2 = Group(
    Rect(0, 0, 400, 400, fill='honeydew'),
    Rect(0, 0, 400, 75, fill='wheat'),
    Label('room 2 - security', 200, 35, size=18),
    Rect(65, 105, 270, 85, fill='lightSteelBlue'),
    Label('clue: first 3 digits of pi', 200, 165, size=14),
    Label('click 3, then 1, then 4', 200, 140, size=15),
    b3,
    b1,
    b4,
    key2,
    Rect(285, 20, 75, 45, fill='lightSteelBlue'),
    Label('next room', 322, 42, size=12),
    Label('find the key after entering the code', 200, 335, size=14),
    count2
)

key3 = Group(
    Circle(105, 205, 12, fill='gold'),
    Rect(105, 201, 35, 8, fill='gold')
)

vent = Group(
    Rect(55, 165, 105, 85, fill='lightGray'),
    Label('vent', 107, 210, size=16)
)

count3 = Label('keys: 2/3', 330, 370, size=14)

room3 = Group(
    Rect(0, 0, 400, 400, fill='lavenderBlush'),
    Rect(0, 0, 400, 75, fill='wheat'),
    Label('room 3 - escape pod', 200, 35, size=18),
    key3,
    vent,
    Rect(245, 130, 100, 180, fill='lightBlue'),
    Label('escape pod', 295, 220, size=17),
    Label('open the vent and get the last key', 200, 335, size=14),
    count3
)

room2.visible = False
room3.visible = False






def onMousePress(x, y):
    if app.scene == 1:
        if not app.crate and crate.hits(x, y):
            crate.visible = False
            app.crate = True

        elif app.crate and key1.hits(x, y):
            key1.visible = False
            app.keys += 1
            count1.value = 'keys: ' + str(app.keys) + '/3'

        elif 285 <= x <= 360 and 135 <= y <= 310:
            if app.keys == 1:
                room1.visible = False
                room2.visible = True
                app.scene = 2

    elif app.scene == 2:
        if b3.hits(x, y) and app.step == 0:
            app.step = 1

        elif b1.hits(x, y) and app.step == 1:
            app.step = 2

        elif b4.hits(x, y) and app.step == 2:
            app.step = 3
            key2.visible = True

        elif key2.visible and key2.hits(x, y):
            key2.visible = False
            app.keys += 1
            count2.value = 'keys: ' + str(app.keys) + '/3'




        
        elif 285 <= x <= 360 and 20 <= y <= 65:
            if app.keys == 2:
                room2.visible = False
                room3.visible = True
                app.scene = 3

    elif app.scene == 3:
        if not app.vent and vent.hits(x, y):
            vent.visible = False
            app.vent = True


        
        elif app.vent and key3.hits(x, y):
            key3.visible = False
            app.keys += 1
            count3.value = 'keys: ' + str(app.keys) + '/3'




        
        elif app.keys == 3 and 245 <= x <= 345 and 130 <= y <= 310:
            app.escaped = True
            Label('you escaped!', 200, 100, size=28, fill='green', bold=True)


cmu_graphics.run()







