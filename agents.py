from pathfinding import find_path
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
    
    def attack(self, target, damage):
        # target.health - damage
        target.health = target.health - damage

        
        if target.health < 0:
            target.health = 0

        print(self.name, "hits", target.name, "for", damage,"| health left:", target.health)


#--------------------------------------------------------------------------------------------------------------
class John(Agent):
    def __init__(self):
        super().__init__("John", 1, 1, "yellow", 100, "WANDER")
        self.danger_distance = 10
        self.previous_square = None 

    def decide(self, threat):
        # if the bad guy is 10 steps away or less then john b lines it and runs
        if self.distance_to(threat) <= self.danger_distance:
            self.state = "FLEE"
            self.flee(threat)
        else:
            self.state = "WANDER"
            self.move_randomly()

    def score_move(self, row_change, column_change, threat):
        new_row = self.row + row_change
        new_col = self.column + column_change

        # cant walk there so give it a rubish score so it never gets picked
        if not is_walkable(new_row, new_col):
            return -1
        if (new_row, new_col) == self.previous_square:
            return -1

        return abs(new_row - threat.row) + abs(new_col - threat.column)


    def flee(self, threat):
        #essieantly act out a step in every direction and the 
        #further the new position is form the terminator
        #the higher the score that position gets#
        #ultimatly the position with the highest score is picked
        up = self.score_move(-1, 0, threat)
        down = self.score_move(1, 0, threat)
        left  = self.score_move(0, -1, threat)
        right = self.score_move(0, 1, threat)
        best = max(up, down, left, right)
#
        # if up > down:
        #     self.move(-1, 0)
        # else:
        #     self.move(1, 0)

        if best <= self.distance_to(threat):
            return
        self.previous_square = (self.row, self.column)

        if best == up:
            self.move(-1, 0)
        elif best == down:
            self.move(1, 0)
        elif best == left:
            self.move(0,-1)
        else:
            self.move(0, 1)
#--------------------------------------------------------------------------------------------------------------
class T800(Agent):
    def __init__(self):
        super().__init__("T-800", 1, 37, "deepskyblue", 200, "FIND_JOHN")


#--------------------------------------------------------------------------------------------------------------
class T1000(Agent):
    def __init__(self):
        super().__init__("T-1000", 37, 1, "white", 250, "SEARCH")  # bad guy so he gets the most health

    def decide(self, target):
        if self.distance_to(target) > 1:
            self.chase(target)

        # i didnt use else here on purpose becuase after he moves he might be close enough to hit so we have to check agian
        if self.distance_to(target) <=1:
            self.state = "ATTACK"
            self.attack(target, 20)



    def chase_greedy(self, target):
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

    def chase(self, target):
        self.state = "PURSUE"
        path = find_path((self.row, self.column), (target.row, target.column))

        # only move if there is acually a path 
        if len(path) > 0:
            nextSquare = path[0]
            self.row = nextSquare[0]
            self.column =  nextSquare[1]