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


#print(len(CITY_MAP), len(CITY_MAP[0]))