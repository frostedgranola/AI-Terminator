import tkinter as tk
from enviroment import CITY_MAP
from simulation import get_result
from display import CELL_SIZE, draw_city, draw_agent
from agents import John, T800, T1000
from simulation import get_result, place_agents

print("AI Terminator simulation starting...")

# the class is like the recipe and this is actualy baking the cake so now they exist
john = John()
t800 = T800()
t1000 = T1000()
#print(john)
place_agents(john, t800, t1000)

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
    t800.decide(john, t1000)
    #t800.move_randomly()
    # t1000.chase(john)
    t1000.decide(john,t800)


    print("Step:", step)
    john.show_status()
    t800.show_status()
    t1000.show_status()
    print("T-1000 energy:", t1000.energy)

    # rub out all the old charcters and draw them again in the new place
    canvas.delete("agents")
    draw_agent(canvas, john)
    draw_agent(canvas,t800)
    draw_agent(canvas, t1000)

    resault = get_result(john, t1000, step)

    # if nobody has won yet set a timer to do it all again and if somebody has then we just dont set the timer so it stops by itself
    if resault == "RUNNING":
        window.after(200, run_step)
    else:
        print("Finished at step", step, "-", resault)
        window.title("AI Terminator - " + resault)

run_step()
window.mainloop()