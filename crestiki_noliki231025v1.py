import turtle  
t = turtle.Turtle()  
screen = turtle.Screen()  
screen.setup(800, 800)  
t.penup()  
t.goto(-150, 150)  
t.speed(0)  
t.pendown()  
  
def square():  
    for i in range(4):  
        t.forward(100)  
        t.right(90)  
          
def field(x= -150, y= 150):  
    for i in range(3):  
        for i in range(3):  
            square()  
            t.forward(100)  
        y = y - 100  
        t.penup()  
        t.goto(x, y)  
        t.pendown()  
          
field()  
t.hideturtle()  
 
list_field = [ 
    # ряд номер 1 
    [-150, 150], #клітинка 0 
    [-50, 150], #клітинка 1 
    [50, 150], #клітинка 2 
    # ряд номер 2 
    [-150,50], #клітинка 3 
    [-50, 50], #клітинка 4 
    [50, 50], #клітинка 5 
    # ряд номер 3 
    [-150, -50], #клітинка 6 
    [-50, -50], #клітинка 7 
    [50, -50] #клітинка 8     
] 

 
def circle(x,y): 
    t.penup() 
    t.goto(x+50,y-100)   
    t.pendown() 
    t.circle(50) 
    turn[0] = 'cross'
 
def krestik(x,y): 
    t.penup() 
    t.goto(x,y) 
    t.pendown() 
    t.goto(x+100, y-100) 
    t.goto(x+100, y) 
    t.goto(x, y-100)    
    turn[0] = 'zero'

def draw(x, y):
    if turn[0]=='cross':
        krestik(x,y)
    else:
        circle(x,y)

list_cells = [
    0,0,0,
    0,0,0,
    0,0,0,
]
x = 0 
y = 0 
turn = ['cross']

def pobeda():
    t.penup()
    t.goto(-150, 0)
    t.pendown()
    t.write("win", font= ("Arial", 50, "bold"))

def line(x_start, y_start, x_end, y_end):
    t.pensize(10)
    t.pencolor("red")
    t.penup()
    t.goto(x_start, y_start)
    t.pendown()
    t.goto(x_end, y_end)


def win():
    for number_cell in range(0,9,3):
        if list_cells[number_cell] == list_cells[number_cell+1] == list_cells[number_cell+2] != 0:
            print("pobeda")
            x = 0
            y = 0
            if number_cell == 0:

                line(x - 150, y + 100, x + 150, y + 100)
            elif number_cell == 3:

                line(x - 150, y, x + 150, y)
            elif number_cell == 6:

                line(x - 150, y - 100, x + 150, y - 100)
            screen.onclick(None)



    for number_cell in range(0,3,1):
        if list_cells[number_cell] == list_cells[number_cell+3] == list_cells[number_cell+6] != 0:
            print("pobeda")
            x = 0
            y = 0
            if number_cell == 0:
                line(x - 100, y + 150, x - 100, y - 150)
            elif number_cell == 1:
                line(x, y + 150, x, y - 150)
            elif number_cell == 2:
                line(x + 100, y + 150, x + 100, y - 150)
            screen.onclick(None)


    if list_cells[0] == list_cells[4] == list_cells[8] != 0:
        print("pobeda")
        x = 0
        y = 0
        line(x - 150, y + 150, x + 150, y - 150)
        
        screen.onclick(None)

    if list_cells[2] == list_cells[4] == list_cells[6] != 0:
        print("pobeda")
        x = 0
        y = 0
        line(x + 150, y + 150, x - 150, y - 150)
        screen.onclick(None)
        
 
def click(x, y): 
    
    if x > list_field[0][0] and x < list_field[1][0] and y < list_field[0][1] and y > list_field[3][1]: 
        if  list_cells[0] == 0:
            draw(x=list_field[0][0], y = list_field[0][1]) 
            if list_cells[0] == 0:
                if turn[0] =="cross":
                    list_cells[0] = 1
                else:
                    list_cells[0] = 2
                win()
        else:
            print("kletka zanyata")

    if x > list_field[1][0] and x < list_field[2][0] and y < list_field[1][1] and y > list_field[4][1]: 
        if  list_cells[1] == 0:
            draw(x=list_field[1][0], y = list_field[1][1])    
            if list_cells[1] == 0:
                if turn[0] =="cross":
                    list_cells[1] = 1
                else:
                    list_cells[1] = 2
                win()
        else:
            print("kletka zanyata")


    if x > list_field[2][0] and x < list_field[2][0]+100 and y < list_field[2][1] and y > list_field[5][1]: 
        if  list_cells[2] == 0:
            draw(x=list_field[2][0], y = list_field[2][1])        
            if list_cells[2] == 0:
                if turn[0] =="cross":
                    list_cells[2] = 1
                else:
                    list_cells[2] = 2
                win()
        else:
            print("kletka zanyata")

    if x > list_field[3][0] and x < list_field[4][0] and y < list_field[3][1] and y > list_field[6][1]: 
        if  list_cells[3] == 0:    
            draw(x=list_field[3][0], y = list_field[3][1])
            if list_cells[3] == 0:
                if turn[0] =="cross":
                    list_cells[3] = 1
                else:
                    list_cells[3] = 2
                win()
        else:
            print("kletka zanyata")

    if x > list_field[4][0] and x < list_field[5][0] and y < list_field[4][1] and y > list_field[7][1]: 
        if  list_cells[4] == 0:
            draw(x=list_field[4][0], y = list_field[4][1]) 
            if list_cells[4] == 0:
                if turn[0] =="cross":
                    list_cells[4] = 1
                else:
                    list_cells[4] = 2
                win()
        else:
            print("kletka zanyata")


    if x > list_field[5][0] and x < list_field[5][0]+100 and y < list_field[5][1] and y > list_field[8][1]: 
        if  list_cells[5] == 0:
            draw(x=list_field[5][0], y = list_field[5][1])
            if list_cells[5] == 0:
                if turn[0] =="cross":
                    list_cells[5] = 1
                else:
                    list_cells[5] = 2
                win()
        else:
            print("kletka zanyata")


    if x > list_field[6][0] and x < list_field[7][0] and y < list_field[6][1] and y < list_field[6][1]+ 100: 
        if  list_cells[6] == 0:
            draw(x=list_field[6][0], y = list_field[6][1])
            if list_cells[6] == 0:
                if turn[0] =="cross":
                    list_cells[6] = 1
                else:
                    list_cells[6] = 2
                win()
        else:
            print("kletka zanyata")


    if x > list_field[7][0] and x < list_field[8][0] and y < list_field[7][1] and y < list_field[7][1]+ 100: 
        if  list_cells[7] == 0:    
            draw(x=list_field[7][0], y = list_field[7][1])
            if list_cells[7] == 0:
                if turn[0] =="cross":
                    list_cells[7] = 1
                else:
                    list_cells[7] = 2
                win()
        else:
            print("kletka zanyata")


    if x > list_field[8][0] and x < list_field[8][0]+100 and y < list_field[8][1] and y < list_field[8][1]+ 100: 
        if  list_cells[8] == 0:
            draw(x=list_field[8][0], y = list_field[8][1])
            if list_cells[8] == 0:
                if turn[0] =="cross":
                    list_cells[8] = 1
                else:
                    list_cells[8] = 2
                win()
        else:
            print("kletka zanyata")



screen.onclick(click) 
turtle.mainloop()