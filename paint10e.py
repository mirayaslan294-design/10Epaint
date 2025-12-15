import turtle
ekran=turtle.Screen()
ekran.bgcolor("pink")
kalem=turtle.Turtle()
kalem.pensize(10)
kalem.color("black")
kalem.shape("circle")
ekran.listen
def başla(x,y):
 kalem.goto(x,y)
 kalem.down()
def ciz(x,y):
 kalem.goto(x,y)
def bitir(x,y):
    kalem.up
ekran.listen
ekran.onclick(başla)
kalem.ondrag(ciz)
kalem.onrelease(bitir)
turtle.done()

