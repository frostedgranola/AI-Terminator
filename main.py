import tkinter as tk
from enviroment import CITY_MAP
from display import CELL_SIZE, draw_city

print("AI Terminator simulation starting...")

window = tk.Tk()
window.title("AI Terminator")

# how many squares there are times how big one square is so the window comes out the right size
# like if you have 10 tiles and each one is 16 wide then you need 160 of space its just that
map_width = len(CITY_MAP[0]) * CELL_SIZE
map_height = len(CITY_MAP)*CELL_SIZE

canvas = tk.Canvas(window, width=map_width, height=map_height)
canvas.pack()  # packs it so we can see the window


draw_city(canvas)

window.mainloop()