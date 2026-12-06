ball = input().split()

balls = 0
over = 1
runs = 0
total = 0
wickets = 0

for i in ball:

    if i == "Wd" or i == "Nb":
        runs += 1
        total += 1

    elif i == "W":
        wickets += 1
        balls += 1

    else:
        r = int(i)
        runs += r
        total += r
        balls += 1

    if balls == 6:
        print("Over", over, ":", runs, "runs, Score", str(total)+"/"+str(wickets))
        over += 1
        balls = 0
        runs = 0

if balls > 0:
    print("Over", over, "(", balls, "balls):", runs, "runs, Score", str(total)+"/"+str(wickets))