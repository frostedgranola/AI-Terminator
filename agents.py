from pathfinding import find_path
import random
from enviroment import is_walkable, SAFE_ROW, SAFE_COLUMN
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
        self.others = []

    def show_status(self):
        print(self.name, "| row:", self.row, "| column:", self.column, "| health:", self.health, "| state:", self.state)
   
   
   
    def is_free(self, row, column):
        if not is_walkable(row, column):
            return False

        # go thru everybody else and see if they are already stood there its like checking if a seat is taken befor you sit down
        for other in self.others:
            if other.row == row and other.column==column:
                return False


        return True

        return True
    def move(self, row_change, column_change):
        # work out where you would end up but dont actually go there yet
        next_row = self.row + row_change
        next_column = self.column + column_change

        # its like looking before you cross the road if its fine then you go and if not you just stay where you are
        if self.is_free(next_column, next_row):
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

    def move_towards(self, target):
        self.go_to(target.row, target.column)   # just go to whereever they are stood

    def go_to(self, row, column):
        # make a list of all the squares that people are stood on so we know where we cant go
        blocked = []
        for other in self.others:
            blocked.append((other.row,other.column))

        path = find_path((self.row, self.column), (row, column), blocked)

        # the path is a list of every square we need to walk on to get there but we only want the frist one
        if len(path) > 0:
            nextSquare = path[0]

            if self.is_free(nextSquare[0], nextSquare[1]):   # dubble check nobody is there
                self.row = nextSquare[0]

                self.column = nextSquare[1]    
    
    def attack(self, target, damage):
        # target.health - damage
        target.health = target.health - damage

        
        if target.health < 0:
            target.health = 0

        print(self.name, "hits", target.name, "for", damage,"| health left:", target.health)


#--------------------------------------------------------------------------------------------------------------
class John(Agent):
    def __init__(self):
        super().__init__("John", 1, 1, "yellow", 100, "GO_TO_SAFETY")
        self.danger_distance = 10
        self.previous_square = None 

    def decide(self, threat):
        # if the bad guy is 10 steps away or less then john b lines it and runs
        if self.distance_to(threat) <= self.danger_distance:
            self.state = "FLEE"
            self.flee(threat)
        else:
            self.state = "GO_TO_SAFETY"
            self.go_to(SAFE_ROW, SAFE_COLUMN)

    def score_move(self, row_change, column_change, threat):
        new_row = self.row + row_change
        new_col = self.column + column_change

        # cant walk there so give it a rubish score so it never gets picked
        if not self.is_free(new_row, new_col):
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
        self.threat_distance = 12

    def decide(self, john, t1000):
        if self.health <= 0:
            self.state = "DESTROYED"
            return

        # this is like a bodygard if the bad guy gets near john then go and get in his way
        # and if not then just go find john and stand near him
        if t1000.distance_to(john) <= self.threat_distance:
            self.state = "INTERCEPT"
            if self.distance_to(t1000) > 1:
                self.move_towards(t1000)
        elif self.distance_to(john) >3:
            self.state = "FIND_JOHN"
            self.move_towards(john)
        else:
            self.state = "GUARD"

        if self.distance_to(t1000) <= 1:
            self.state = "ATTACK"
            self.attack(t1000, 25)


#--------------------------------------------------------------------------------------------------------------
class T1000(Agent):
    def __init__(self):
        super().__init__("T-1000", 37, 1, "white", 250, "SEARCH")
        self.energy = 100
        self.sprint_distance = 15
        self.vision_distance = 20
        self.last_seen = None
        self.search_square = None

    def decide(self, john, t800):
        if self.health <= 0:
            self.state = "DESTROYED"
            return   

        if self.distance_to(t800) <= 1 and t800.health > 0:
            self.state = "FIGHT_T800"
            self.attack(t800, 20)
            return

        # if he can see john go after him and if he cant then go look where he last saw him and if theres nothing there just wander about looking
        if self.distance_to(john) <= self.vision_distance:
            self.last_seen = (john.row, john.column)
            self.search_square = None
            if self.distance_to(john) > 1:
                self.chase(john)
        elif self.last_seen is not None:
            self.investigate()
        else:
            # self.chase(john)
            self.search()

        # i didnt use else here on purpose becuase after he moves he might be close enough to hit so we have to check agian
        if self.distance_to(john) <=1:
            self.state = "ATTACK"
            self.attack(john, 20)

    def is_near(self, square):
        return abs(self.row - square[0]) + abs(self.column - square[1]) <= 1

    def investigate(self):
        self.state = "INVESTIGATE"
        self.energy = min(self.energy + 5, 100)
        self.go_to(self.last_seen[0],self.last_seen[1])

        if self.is_near(self.last_seen):
            self.last_seen = None


    def search(self):
        self.state = "SEARCH"
        self.energy = min(self.energy + 5, 100)

        # pick a random place to go look and keep picking if its inside a wall
        while self.search_square is None or not is_walkable(self.search_square[0], self.search_square[1]):
            self.search_square = (random.randint(0, 38), random.randint(0, 38))

        self.go_to(self.search_square[0], self.search_square[1])

        if self.is_near(self.search_square):
            self.search_square =  None

    # old way of chasing he kept getting stuck on walls
    def chase_greedy(self, target):
        self.state = "PURSUE"
        row_distance = abs(self.row - target.row)
        colum_distance = abs(self.column - target.column)
        # print("chasing", row_distance, colum_distance)

        # so here we check which way we are furthest away from the target and we go that way first
        if row_distance > colum_distance:
            if target.row < self.row:
                self.move(-1, 0)   # minus 1 means go up cos row 0 is at the top
            else:
                self.move(1,0)
        else:

            if target.column < self.column:
                self.move(0, -1)
            elif target.column > self.column:
                self.move(0, 1)

    def chase(self, target):
        # if john is close and we arent too tired then sprint which just means take 2 steps insted of 1
        if self.distance_to(target) <= self.sprint_distance and self.energy >= 10:
            self.state = "SPRINT"
            self.energy = self.energy - 10
            self.move_towards(target)

            if self.distance_to(target) >1:
                self.move_towards(target)

        else:
            self.state = "PURSUE"
            # get a bit of energy back 
            self.energy = min(self.energy + 5, 100)
            self.move_towards(target)
    

#--------------------------------------------------------------------------------------------------------------
