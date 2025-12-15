import turtle

ekran=turtle.Screen()
turtle.bgcolor("purple")
kalem=turtle.Turtle()
kalem.color("pink")
kalem.pensize(5)
kalem.shape("circle")
def basla(x,y):
    kalem.goto(x,y)
    kalem.down(x,y)
def ciz(x,y):
    kalem.goto(x,y)
def bitir(x,y):
    kalem.up()
def kirmizi():
    kalem.color("red")
def temizle():
    kalem.clean()
def artir():
    kalem.pensize(kalem.pensize()+14)
ekran.listen()
ekran.onclick(basla)

kalem.ondrag(ciz)
kalem.onrelease(bitir)
ekran.onkeypress(kirmizi,"k")
ekran.onkeypress(temizle,"i")
ekran.onkeypress(artir,"a")
turtle.done()
