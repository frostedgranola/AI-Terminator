import random
from enviroment import is_walkable

# this is like a blank form that every charcter has to fill in
# they all need a name and a place to stand and some health so you write it once here instead of 3 times
class Agent:
    def __init__(self, name, row, column, colour, health, state):
        self.name = name
        self.row = row
        self.column = column
        self.colour = colour
        self.health = health
        self.state = state   

    def show_status(self):
        print(self.name, "| row:", self.row, "| column:", self.column, "| health:", self.health, "| state:", self.state)

    def move(self, row_change, column_change):
        # work out where you would end up but dont actually go there yet
        next_row = self.row + row_change
        next_column = self.column + column_change

        # its like looking before you cross the road if its fine then you go and if not you just stay where you are
        if is_walkable(next_row, next_column):
            self.row = next_row
            self.column = next_column


    def move_randomly(self):
        # role a 4 sided dice to see which way to go
        which_way = random.choice(["up", "down", "left", "right"])

        # up is - 1 which doesnt make sense but row 0 is at the 
        # top so going up means the number gets smaller
        if which_way == "up":
            self.move(-1, 0)
        elif which_way == "down":
            self.move(1, 0)
        elif which_way == "left":
            self.move(0,-1)
        elif which_way == "right":
            self.move(0, 1)
        else:
            pass  # shouldnt ever get here but just incase to avoid eror
    
    # work out how far john is
    def distance_to(self, other):
        row_distance = abs(self.row - other.row)
        column_distance = abs(self.column - other.column)
        return row_distance + column_distance



# john is an agent but with the form allready filled in
# the super thing just means go and run the init from the Agent one up there and give it all this stuff
class John(Agent):
    def __init__(self):
        super().__init__("John", 1, 1, "yellow", 100, "WANDER")

class T800(Agent):
    def __init__(self):
        super().__init__("T-800", 1, 37, "deepskyblue", 200, "FIND_JOHN")



class T1000(Agent):
    def __init__(self):
        super().__init__("T-1000", 37, 1, "white", 250, "SEARCH")  # bad guy so he gets the most health

    def chase(self, target):
        self.state = "PURSUE"
        row_distance = abs(self.row - target.row)
        colum_distance = abs(self.column - target.column)
        # print("chasing", row_distance, colum_distance)
        
        if row_distance > colum_distance:
            if target.row < self.row:
                self.move(-1, 0)
            else:
                self.move(1, 0)
        else:
            if target.column < self.column:
                self.move(0, -1)
            elif target.column > self.column:
                self.move(0, 1)    

    