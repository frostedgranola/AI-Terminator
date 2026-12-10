import tkinter as tk
from enviroment import CITY_MAP
from display import CELL_SIZE, draw_city, draw_agent
from agents import John, T800, T1000

print("AI Terminator simulation starting...")

# the class is like the recipe and this is actualy baking the cake so now they exist
john = John()
t800 = T800()
t1000 = T1000()
#print(john)

john.show_status()
t800.show_status()
t1000.show_status()


window = tk.Tk()
window.title("AI Terminator")

# how many squares there are times how big one square is so the window comes out the right size
map_width = len(CITY_MAP[0]) * CELL_SIZE
map_height = len(CITY_MAP)*CELL_SIZE

canvas = tk.Canvas(window, width=map_width, height=map_height)
canvas.pack()  # if you forget this bit nothing shows up and you sit there wondering why

# city has to go first or it gets painted over the top of everyone and they dissapear
draw_city(canvas)
step = 0


def run_step():
    global step
    step = step + 1   

   
    if step < 0:
        pass

    john.decide(t1000)
    t800.move_randomly()
    t1000.chase(john)

    #print out the steps for testing so we can track if anything goes wrong
    print("Step:", step, "| John:", john.state, john.row, john.column, "| T-1000:", t1000.state, t1000.row, t1000.column, "| distance:", t1000.distance_to(john))
    
    # rub out all the old charcters and draw them again in the new place
    canvas.delete("agents")
    draw_agent(canvas, john)
    draw_agent(canvas,t800)
    draw_agent(canvas, t1000)
    #wait 200 milis and repeat
    window.after(200, run_step)  


run_step()
window.mainloop()

