t = int(input())

for _ in range(t):
    n = int(input())
    original = n

    while True:
        n = (n + 1) % 1000000
        s = str(n).zfill(6)

        if s[0] == s[5] and s[1] == s[4] and s[2] == s[3]:
            break

    distance = (n - original) % 1000000

    print(s, distance)