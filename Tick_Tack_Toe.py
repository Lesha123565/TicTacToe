import turtle

pen = turtle.Turtle()
pen.speed(0)
pen.color("green")
pen.pensize(5)
screen = turtle.Screen()
screen.setup(0.5, 0.5)
screen.bgcolor("light blue")
screen.title("game")

def draw_field():
    y = 150
    for i in range(3):
        pen.penup()
        pen.goto(-150, y)
        pen.pendown()
        for i in range(3):
            for i in range(4):
                pen.forward(100)
                pen.right(90)
            pen.forward(100)
        y -=100

draw_field()

def draw_cross(x,y):
    pen.color("red")
    pen.penup()
    pen.goto(x, y)
    pen.pendown()   
    pen.goto(x + 100, y-100)
    pen.penup()
    pen.goto(x, y-100)
    pen.pendown()
    pen.goto(x + 100, y)
def draw_circle(x, y):
    pen.color('blue')
    pen.penup()
    pen.goto(x + 50, y-100)
    pen.pendown()
    pen.circle(50)
game = ["goes_on"]
def win(x, y, x2, y2, figure):
    pen.color("orange")
    pen.penup()
    pen.goto(x,y)
    pen.pendown()
    pen.goto(x2, y2)
    pen.penup()
    pen.goto(-300, 0)
    pen.write(arg = f"ПЕРЕМОГА\n{figure}!", font = ("Arial, 20"))
    game[0] = "over"
switch_figure = [True]
cells = [
    0, 0, 0,
    0, 0, 0,
    0, 0, 0
]
def click(x,y):
    
    if -150 <= x <= -50:
        cell_x = -150
        cell_index = 0
    elif -50 <= x <= 50:
        cell_x = -50
        cell_index = 1
    elif 50 <= x <= 150:
        cell_x = 50
        cell_index = 2
    if 150 >= y >= 50:
        cell_y = 150
    elif 50 >= y >= -50:
        cell_y = 50
        cell_index += 3
    elif -50 >= y >= -150:
        cell_y = -50
        cell_index += 6
    if game[0] == "goes_on":    
        if cells[cell_index] == 0:
            if switch_figure[0] == True:
                draw_circle(cell_x, cell_y)
                switch_figure[0] = False
                cells[cell_index] = "circle"
            else:
                draw_cross(cell_x, cell_y)
                switch_figure[0] = True
                cells[cell_index] = "cross"
            if cells[0] == "circle" and cells[1] == "circle" and cells[2] == "circle":
                win(-150, 100, 150, 100,"НОЛИКІВ" )
            if cells[0] == "cross" and cells[1] == "cross" and cells[2] == "cross":
                win(-150, 100, 150, 100,"ХРЕСТИКІВ" )
            if cells[3] == "circle" and cells[4] == "circle" and cells[5] == "circle":
                win(-150, 0, 150, 0,"НОЛИКІВ" )
            if cells[3] == "cross" and cells[4] == "cross" and cells[5] == "cross":
                win(-150, 0, 150, 0,"ХРЕСТИКІВ" )
            if cells[6] == "circle" and cells[7] == "circle" and cells[8] == "circle":
                win(-150, -100, 150, -100,"НОЛИКІВ" )
            if cells[6] == "cross" and cells[7] == "cross" and cells[8] == "cross":
                win(-150, -100, 150, -100,"ХРЕСТИКІВ" )   
            if cells[0] == "circle" and cells[3] == "circle" and cells[6] == "circle":
                win(-100, 150, -100, -150,"НОЛИКІВ" )
            if cells[0] == "cross" and cells[3] == "cross" and cells[6] == "cross":
                win(-100, 150, -100, -150,"ХРЕСТИКІВ" )
            if cells[1] == "circle" and cells[4] == "circle" and cells[7] == "circle":
                win(0, 150, 0, -150,"НОЛИКІВ" )
            if cells[1] == "cross" and cells[4] == "cross" and cells[7] == "cross":
                win(0, 150, 0, -150,"ХРЕСТИКІВ" )
            if cells[2] == "circle" and cells[5] == "circle" and cells[8] == "circle":
                win(100, 150, 100, -150,"НОЛИКІВ" )
            if cells[2] == "cross" and cells[5] == "cross" and cells[8] == "cross":
                win(100, 150, 100, -150,"ХРЕСТИКІВ" )
            if cells[0] == "circle" and cells[4] == "circle" and cells[8] == "circle":
                win(-150, 150, 150, -150,"НОЛИКІВ" )
            if cells[0] == "cross" and cells[4] == "cross" and cells[8] == "cross":
                win(-150, 150, 150, -150,"ХРЕСТИКІВ" )
            if cells[2] == "circle" and cells[4] == "circle" and cells[6] == "circle":
                win(150, 150, -150, -150,"НОЛИКІВ" )
            if cells[2] == "cross" and cells[4] == "cross" and cells[6] == "cross":
                win(-150, 150, 150, -150,"ХРЕСТИКІВ" )
        
            
screen.onclick(click)


    
    
    
turtle.mainloop()