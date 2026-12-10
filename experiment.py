# this file is for the testing, it will run the program 1000 times
# 500 of thoese times with t800 and 500 without, this should be a large
#enough sample size to give us a good average for how having t800
#affects johns survivabillity
import csv
import matplotlib.pyplot as plt
from agents import John, T800, T1000
from simulation import get_result, place_agents
RUNS = 500

#plays one new game,creating 3 charecters and positioning them rand
def run_simulation(use_t800):
    john = John()
    t800 = T800()
    t1000 = T1000()
    place_agents(john, t800, t1000)

    if not use_t800:
        t800.health = 0

    step = 0
    result = "RUNNING"

    while result == "RUNNING":
        step = step + 1
        john.decide(t1000)
        t800.decide(john, t1000)
        t1000.decide(john, t800)
        result = get_result(john, t1000, step)

    return [result, step, john.health, t1000.health]

#plays through 500 games and writes each game stats to a CSV as one row
def run_group(name, use_t800, writer):
    survived = 0
    total_steps = 0

    for run in range(RUNS):
        data = run_simulation(use_t800)
        writer.writerow([name, run + 1] + data)
        total_steps = total_steps + data[1]

        if data[0] != "John was eliminated":
            survived = survived + 1

    return [survived, total_steps / RUNS]


file = open("results.csv", "w", newline="")
writer = csv.writer(file)
writer.writerow(["group", "run", "result", "steps", "john_health", "t1000_health"])

with_t800 = run_group("With T-800", True, writer)
without_t800 = run_group("Without T-800", False, writer)
file.close()

print("With T-800: John survived", with_t800[0], "of", RUNS, "| average steps:", with_t800[1])
print("Without T-800: John survived", without_t800[0], "of", RUNS, "| average steps:", without_t800[1])

plt.bar(["With T-800", "Without T-800"], [with_t800[0], without_t800[0]])
plt.title("How often John survived")
plt.ylabel("Survived (out of " + str(RUNS) + " runs)")
plt.ylim(0, RUNS)
plt.savefig("survival_graph.png")
plt.show()