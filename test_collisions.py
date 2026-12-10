from agents import John, T800, T1000
from simulation import get_result, place_agents

shared_squares = 0

for run in range(100):
    john = John()
    t800 = T800()
    t1000 = T1000()
    place_agents(john, t800, t1000)
    step = 0

    while get_result(john, t1000, step) == "RUNNING":
        step = step + 1
        john.decide(t1000)
        t800.decide(john, t1000)
        t1000.decide(john, t800)

        if john.distance_to(t800) == 0:
            shared_squares = shared_squares + 1
        if john.distance_to(t1000) == 0:
            shared_squares = shared_squares + 1
        if t800.distance_to(t1000) == 0:
            shared_squares = shared_squares + 1

print("Times two agents shared a square in 100 runs:", shared_squares)