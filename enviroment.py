# every single letter is one square on the map and you read it like a book left to right then down
# . = road   B = building   X = closed road   S = safe zone
#CITY_MAP = [[0]*39]*39     tried it with numbers first but i couldnt see what was going on
CITY_MAP = [
    ".......................................",
    ".......................................",
    ".......................................",
    "...BBB...BBB...BBB...BBB...BBB...BBB...",
    "...BBB...BBB...BBB...BBB...BBB...BBB...",
    "...BBB...BBB...BBB...BBB...BBB...BBB...",
    "..........X............................",   # the X is a blocked off road
    "..........X............................",
    "..........X............................",
    "...BBB...BBB...BBB...BBB...BBB...BBB...",
    "...BBB...BBB...BBB...BBBXXXBBB...BBB...",
    "...BBB...BBB...BBB...BBB...BBB...BBB...",
    ".......................................",
    ".......................................",
    ".......................................",

    "...BBB...BBB...BBB...BBB...BBB...BBB...",
    "...BBB...BBBXXXBBB...BBB...BBB...BBB...",
    "...BBB...BBB...BBB...BBB...BBB...BBB...",
    "............................X..........",
    "............................X..........",
    "............................X..........",
    "...BBB...BBB...BBB...BBB...BBB...BBB...",
    "...BBB...BBB...BBB...BBB...BBB...BBB...",
    "...BBB...BBB...BBB...BBB...BBB...BBB...",
    ".......................................",
    ".......................................",
    ".......................................",
    "...BBB...BBB...BBB...BBB...BBB...BBB...",
    "...BBB...BBB...BBB...BBB...BBBXXXBBB...",
    "...BBB...BBB...BBB...BBB...BBB...BBB...",
    "................X......................",
    "................X......................",
    "................X......................",
    "...BBB...BBB...BBB...BBB...BBB...BBB...",
    "...BBB...BBB...BBB...BBB...BBB...BBB...",
    "...BBB...BBB...BBB...BBB...BBB...BBB...",
    "....................................SSS",
    "....................................SSS",
    "....................................SSS",   # finish is down here in the corner
]

SAFE_ROW = 37
SAFE_COLUMN = 37

#print(len(CITY_MAP), len(CITY_MAP[0]))


#we need to check the edges first as going past the bottom or right edge
#would crash the program and give me an index error
#the roesen we check for less than 0 is simple, python wont crash us
#on a negative number, so -1 is the bottom of the map, but without this 
#chcek someone could just walk off the map from the top and appear at the bottom
# asks can i stand here yes or no so that we dont have anyone running throught he buildiungs
def is_walkable(row, column):
    # first check its even on the map cos if you walk off the edge theres nothing there and it all goes wrong
    if row < 0 or row >= len(CITY_MAP):
        return False
    if column < 0 or column >= len(CITY_MAP[0]):
        return False


    this_sqare = CITY_MAP[row][column]
    # only roads and the safe zone are aloud so if its a building or a closed road this comes out as False by itself
    return this_sqare == "." or this_sqare  == "S"