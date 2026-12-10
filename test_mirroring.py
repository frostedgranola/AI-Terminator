from agents import John, T1000

john = John()
john.row = 0
john.column = 11

# 11 take away 1 is 10 so they are exacly 10 apart which is the furthest away john can be and still get scared
t1000 = T1000()
t1000.row = 0
t1000.column = 1

for turn in range(10):
    john.decide(t1000)
    t1000.chase(john)

    print("Turn:", turn + 1, "| John:", john.state, john.row, john.column, "| T-1000:",t1000.row, t1000.column)