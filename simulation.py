from enviroment import CITY_MAP

# MAX_STEPS = 50
MAX_STEPS = 500


def get_result(john, step):
    # check if john is dead first becuase if hes dead it doesnt matter 
    if john.health <= 0:
        return "John was eliminated"
    elif CITY_MAP[john.row][john.column] == "S":   # S is for safe zone
        return "John reached the safe zone"
    elif step>= MAX_STEPS:
        return "Time ran out"

    else:
        return "RUNNING"   