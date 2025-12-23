import os
import turtle
import random


score = 0
game_over = False
playwindow = turtle.Screen()
playTurtle = turtle.Turtle()
# Resolve asset paths relative to this script so GIF files are found
ASSETS_DIR = os.path.dirname(__file__)
def res(name):
    return os.path.join(ASSETS_DIR, name)

playwindow.addshape(res("pl.gif"))
playTurtle.shape(res("pl.gif"))
playwindow.setup(width=1200, height=650)
playwindow.bgpic(res("bgfirst.gif"))
playTurtle.penup()


def level1(a, b):
    playTurtle.hideturtle()
    hei = 650
    wid = 1200
    ff = ('Arial', 40, 'bold')
    ff2 = ('Arial', 100, 'bold')

    wn = playwindow
    wn.addshape(res('target6.gif'))
    wn.addshape(res("rm.gif"))
    wn.addshape(res("gm.gif"))
    wn.addshape(res("bm.gif"))
    wn.setup(width=wid, height=hei)
    wn.bgpic(res('background.gif'))
    trlist = []
    ycord = [170, -85]
    xcord = [-10, -420, 370]
    score_counter = turtle.Turtle()
    time = turtle.Turtle()
    bm = turtle.Turtle()
    bm.hideturtle()
    bm.shape(res("bm.gif"))
    rm = turtle.Turtle()
    rm.hideturtle()
    rm.shape(res("rm.gif"))
    gm = turtle.Turtle()
    gm.hideturtle()
    gm.shape(res("gm.gif"))
    rm.penup()
    gm.penup()
    bm.penup()

    def rm1():
        if not game_over:
            hidetr()
            rm.goto(random.choice(xcord), random.choice(ycord))
            rm.showturtle()
            wn.ontimer(rm.hideturtle, 1500)
            wn.ontimer(rm1, 12000)
            rm.onclick(rmscorecounter)

    def rmscorecounter(x, y):
        global score
        score += 5
        score_counter.clear()
        score_counter.write(f'Score: {score}', False, 'center', ff)

    def bm1():
        if not game_over:
            hidetr()
            bm.goto(random.choice(xcord), random.choice(ycord))
            bm.showturtle()
            wn.ontimer(bm.hideturtle, 1500)
            wn.ontimer(bm1, 7000)
            bm.onclick(bmscorecounter)

    def bmscorecounter(x, y):
        global score
        score += 2
        score_counter.clear()
        score_counter.write(f'Score: {score}', False, 'center', ff)

    def gm1():
        if not game_over:
            hidetr()
            gm.goto(random.choice(xcord), random.choice(ycord))
            gm.showturtle()
            wn.ontimer(gm.hideturtle, 1500)
            wn.ontimer(gm1, 9000)
            gm.onclick(gmscorecounter)

    def gmscorecounter(x, y):
        global score
        score += 3
        score_counter.clear()
        score_counter.write(f'Score: {score}', False, 'center', ff)

    def set_score_counter():

        topp = wn.window_height() / 2
        y = topp * 0.8

        score_counter.hideturtle()
        score_counter.penup()
        score_counter.setpos(-500, y)
        score_counter.color('red')
        score_counter.write('Score: 0', False, 'center', ff)

    def settr(xc, yc):

        tr = turtle.Turtle()
        tr.shape(res('target6.gif'))
        tr.penup()
        tr.goto(xc, yc)
        tr.onclick(scorecounter)
        trlist.append(tr)

    def hidetr():
        for tr in trlist:
            tr.hideturtle()

    def showrandomtr():
        if not game_over:
            hidetr()
            random.choice(trlist).showturtle()
            wn.ontimer(showrandomtr, 700)

        if game_over:
            hidetr()

    def cordloop():
        for xc in xcord:
            for yc in ycord:
                settr(xc, yc)

    def scorecounter(x, y):
        global score
        score += 1
        score_counter.clear()
        score_counter.write(f'Score: {score}', False, 'center', ff)

    def timefunc(t):
        global game_over
        time.hideturtle()
        time.penup()
        time.color('red')
        topp = wn.window_height() / 2
        y = topp * 0.9
        time.setposition(480, y - 30)
        time.clear()
        if t > 0:

            time.clear()
            time.write(f'Time : {t}', False, 'center', ff)
            wn.ontimer(lambda: timefunc(t - 1), 1000)

        else:

            time.clear()
            hidetr()
            time.setposition(0, 0)
            time.write('Game Over', False, 'center', ff2)
            game_over = True
            hidetr()

    turtle.tracer(0)

    rm1()

    bm1()

    gm1()

    set_score_counter()

    timefunc(30)

    cordloop()

    hidetr()

    showrandomtr()

    turtle.tracer(1)

    # use the existing mainloop from the main window; do not start a nested mainloop here


turtle.tracer(0)
playTurtle.onclick(level1)
playwindow.mainloop()
turtle.tracer(1)
