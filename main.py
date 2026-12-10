from enviroment import CITY_MAP   # this grabs the map from the other file so i dont have to paste the whole thing in here again

print("AI Terminator simulation starting...")


# goes thru the map one line at a time and prints it so you can acctually see the city
for map_rww in CITY_MAP:
    print(map_rww)
    #print(map_rww[0])


print("Rows:", len(CITY_MAP))
print("Columns:",  len(CITY_MAP[0]))  # only need to mesure the first line cos they are all the same length