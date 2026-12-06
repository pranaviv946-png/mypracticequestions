n = int(input())
a = list(map(int, input().split()))

maxlen = 1
curlen = 1

start = 1
best = 1

for i in range(1, n):

    if a[i] > a[i-1]:
        curlen += 1
    else:
        curlen = 1
        start = i + 1

    if curlen > maxlen:
        maxlen = curlen
        best = start

print(maxlen, best)