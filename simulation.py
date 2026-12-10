from enviroment import CITY_MAP
import random
from enviroment import CITY_MAP, SAFE_ROW, SAFE_COLUMN, is_walkable

# MAX_STEPS = 50
MAX_STEPS = 500


def get_result(john, t1000, step):
    # check if john is dead first becuase if hes dead it doesnt matter if hes stood in the safe zone he still lost
    if john.health <= 0:
        return "John was eliminated"
    elif t1000.health <= 0:
        return "T-1000 was destroyed"  
    elif CITY_MAP[john.row][john.column] == "S":   # S is for safe zone
        return "John reached the safe zone"
    elif step>= MAX_STEPS:
        return "Time ran out"

    else:
        return "RUNNING"  


def place_randomly(agent):
    agent.row = random.randint(0, 38)
    agent.column = random.randint(0,38)

    # if we land in a wall then roll the dice again and keep rolling untill we get somewhere you can acctually stand
    while not is_walkable(agent.row, agent.column):
        agent.row = random.randint(0, 38)
        agent.column = random.randint(0, 38)


def place_agents(john, t800, t1000):
    # john.row = 1
    # john.column = 1
    place_randomly(john)
    # john has to start far away from the safe zone or its too easy and he just wins straight away
    while abs(john.row - SAFE_ROW) + abs(john.column - SAFE_COLUMN) < 25:
        place_randomly(john)

    place_randomly(t800)
    while t800.distance_to(john) < 20:
        place_randomly(t800)


    place_randomly(t1000)
    while t1000.distance_to(john) < 20 or t1000.distance_to(t800) < 10:
        place_randomly(t1000)

    john.others = [t800, t1000]
    t800.others = [john, t1000]
    t1000.others = [john, t800]