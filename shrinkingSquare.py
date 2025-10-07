import turtle

turtle_screen = turtle.Screen()
turtle_screen.bgcolor("light green")
turtle_screen.title("Turtle Python")

turtle_instance = turtle.Turtle()
turtle_instance.color("blue")

def shringkingSquare(size):
    for i in range(4):
        turtle_instance.forward(size)
        turtle_instance.left(90)
        size = size -5

shringkingSquare(150)
shringkingSquare(130)
shringkingSquare(110)
shringkingSquare(90)
shringkingSquare(80)
shringkingSquare(60)
shringkingSquare(40)
shringkingSquare(20)
shringkingSquare(10)

turtle.done()