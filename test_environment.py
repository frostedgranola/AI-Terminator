from enviroment import is_walkable

print("Road, should be True:", is_walkable(1, 1))
print("Safe zone, should be True:", is_walkable(37, 37))
print("Building, should be False:", is_walkable(3, 3))
print("Closed road, should be False:", is_walkable(6, 10))
print("Off the top, should be False:", is_walkable(-1, 0))
print("Off the right, should be False:", is_walkable(0, 39))