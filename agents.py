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