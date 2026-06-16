import turtle

pen = turtle.Turtle()
pen.pencolor("black")
pen.speed(0)
pen.hideturtle()

screen = turtle.Screen()
screen.title("game")
screen.bgcolor("blue")



def square():
    for i in range(4):
        pen.forward(100)
        pen.right(90)
        
def line():
    for i in range(3):
        square()
        pen.forward(100)
        
def three_rows():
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
        y -= 100
three_rows()
def draw_x(x,y):
    pen.penup()
    pen.goto(x, y)
    pen.pendown()
    pen.goto(x + 100, y - 100)
    pen.goto(x + 100, y)
    pen.goto(x, y - 100)

def draw_o(x, y):
    pen.penup()
    pen.goto(x + 50, y-100)
    pen.pendown()
    pen.circle(50)

flag_var = ["cross"]
check_list = [0,0,0,  
              0,0,0,
              0,0,0]
def click(x, y):
    if -150 < x < -50: 
        cell_x = -150 
        col = 0
    elif -50 < x < 50: 
        cell_x = -50 
        col = 1
    elif 50 < x < 150: 
        cell_x = 50 
        col = 2

    if 150 > y > 50: 
        cell_y = 150 
        row = 0
    elif 50 > y > -50: 
        cell_y = 50 
        row = 1
    elif -50 > y > -150: 
        cell_y = -50 
        row = 2
        
    index = row * 3 + col
    if check_list[index] == 0:
        if flag_var[0] == "cross":
            draw_x(cell_x, cell_y)
            check_list[index] = 1
            flag_var[0] = "zero" 

        elif flag_var[0] == "zero":
            draw_o(cell_x, cell_y)
            check_list[index] = 2
            flag_var[0] = "cross"
        
       
        for row in range(3):
            if check_list[row*3] == check_list[row*3+1] == check_list[row*3+2] != 0:
                pen.write("win")
       
        for col in range(3):
            if check_list[col] == check_list[col+3] == check_list[col+6] != 0:
                pen.write("win", align="center", font=("Arial", 60, "normal"))
      
        if check_list[0] == check_list[4] == check_list[8] != 0:
            pen.write("win", align="center", font=("Arial", 60, "normal"))
            
        if check_list[2] == check_list[4] == check_list[6] != 0:
            pen.write("win", align="center", font=("Arial", 60, "normal"))
            
screen.onclick(click)



turtle.mainloop()