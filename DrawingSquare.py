# Imports turtle module to use
import turtle      

# Method 1: Using only print statements to draw a square

turtle.forward(5) # Draws a line forward
turtle.left(90) # Makes a 90 degrees angle to the left
# The above sequence repeats so forth (total - 4 times to complete a square)
turtle.forward(5) 
turtle.left(90) 
turtle.forward(5)
turtle.left(90)
turtle.forward(5)
turtle.left(90)

# Method 2: Using for loop to repeat the sequence 3 times

turtle.color("blue") # Color of the pen / The color it uses to draw the line = red
turtle.pensize(25) # Pensize = 10
turtle.fillcolor("red") # The color of the shape fill = blue

turtle.penup() # To lift the pen up
turtle.goto(0,-180) # Positions itself down
turtle.pendown() # Lowers the pen down to draw with the pen again 

turtle.begin_fill() # It begins filling the shape blue

for i in range(4): # Starts a loop and iterates 4 times 
    turtle.forward(200) # It moves the line foward
    turtle.left(90) # Angles the pen 90 degrees towards left 
    turtle.forward(200) # It draws by moving line forward again

turtle.end_fill() # It ends filling the shape blue
     
turtle.done() # Program is over and displays the final result
