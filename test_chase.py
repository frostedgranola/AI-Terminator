from agents import John, T1000

# put john and the t1000 on the same row so i can test if the chasing acutally works
john = John()
john.row = 22
john.column = 7

t1000 = T1000()
t1000.row =  22
t1000.column = 1




for turn in range(10):
    t1000.chase(john)
    print("Turn:", turn + 1, "| T-1000 at:", t1000.row, t1000.column, "| distance:", t1000.distance_to(john))