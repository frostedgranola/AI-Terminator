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


def run_step():
    john.move_randomly()
    t800.move_randomly()
    t1000.move_randomly()
    #john.show_status()

    # its like a flip book you rub out the old circles and draw them agian in the new place and it looks like they are walking
    canvas.delete("agents")
    draw_agent(canvas, john)
    draw_agent(canvas, t800)
    draw_agent(canvas, t1000)

    # repeat every 200 milis foreverrrr
    window.after(200, run_step)

run_step()


window.mainloop()