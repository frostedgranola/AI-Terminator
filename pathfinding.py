import random
from enviroment import is_walkable


def find_path(start, goal, blocked):
    queue = [start]
    came_from = {start: None}
    checked = 0

    while len(queue) > 0:
        current = queue.pop(0)
        checked = checked + 1

        if current == goal:
            break

        row = current[0]
        column = current[1]
        neigbours = [(row - 1, column), (row + 1, column), (row, column - 1), (row,column + 1)]
        random.shuffle(neigbours)   # mix them up so he doesnt go the exact same way evrytime

        for square in neigbours:
            # somebody is stood there so skip it unless its the place we are trying to get to
            if square in blocked and square != goal:
                continue

            if is_walkable(square[0], square[1]) and square not in came_from:
                queue.append(square)
                came_from[square] = current  

    # print("checked", checked, "squares")

    if goal not in came_from:
        return []


    path = []
    square = goal

    # now we start at the end and walk backwards 
    while square != start:
        path.append(square)
        square = came_from[square]

    path.reverse() 
    return path