from enviroment import CITY_MAP

CELL_SIZE = 16    # how big each square is in pixels if you make this bigger the hole map gets bigger


# you give it a letter and it gives you back a colour thats literaly it
def get_colour(square):
    if square == "B":
        return "sienna"
    elif square == "X":
        return "red"
    elif square == "S":
        return "green"
    else:
        return "black"



def draw_city(canvas):
    # loop to colour in all the squares
    for row in range(len(CITY_MAP)):
        for column in range(len(CITY_MAP[0])):
            square = CITY_MAP[row][column]
            sqaure_colour = get_colour(square)
            

            # just incase it comes back with nothing
            if sqaure_colour is None:
                sqaure_colour = "black"

            # the computer doesnt know what a square is it only knows corners so you have to tell it where the top left one is and where the bottom right one is
            left_side = column * CELL_SIZE
            top = row * CELL_SIZE
            rightSide  = left_side + CELL_SIZE
            bottom = top + CELL_SIZE

            #canvas.create_rectangle(left_side, top, CELL_SIZE, CELL_SIZE, fill=sqaure_colour)
            canvas.create_rectangle(left_side, top, rightSide, bottom, fill=sqaure_colour, outline="gray20")






# same idea as the squares but its a circle this time
# you still give it corners even tho circles dont have any it just draws the bigest circle that fits in the box

def draw_agent(canvas, agent):
    left = agent.column * CELL_SIZE
    top = agent.row * CELL_SIZE
    right = left + CELL_SIZE
    bottom = top + CELL_SIZE

    canvas.create_oval(left, top, right, bottom, fill=agent.colour, tags="agents")