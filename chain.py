p = int(input())
n = int(input())
w = input().lower().split()

seen = [w[0]]
long = w[0]

for i in range(1, n):

    player = i % p + 1

    if len(w[i]) < 3:
        print("Player", player, "loses at turn", i+1, ": TOO SHORT")
        break

    if w[i][0] != w[i-1][-1]:
        print("Player", player, "loses at turn", i+1, ": WRONG START")
        break

    if w[i] in seen:
        print("Player", player, "loses at turn", i+1, ": REPEATED")
        break

    seen.append(w[i])

    if len(w[i]) > len(long):
        long = w[i]

else:
    print("No one lost. Longest word:", long)