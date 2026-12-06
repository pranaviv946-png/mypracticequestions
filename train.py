n = int(input())
a = list(map(int, input().split()))

total = sum(a)

if total % n != 0:
    print(-1)

else:

    avg = total // n

    moves = 0
    extra = 0

    for i in range(n-1):

        extra = extra + a[i] - avg

        moves += abs(extra)

    print(moves)