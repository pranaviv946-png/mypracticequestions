n, b = map(int, input().split())
a = list(map(int, input().split()))

d = {0: 1}
total = 0
count = 0
longest = 0

for i in range(n):
    total += a[i]

    need = total - b

    if need in d:
        count += d[need]

    if total not in d:
        d[total] = 0

    d[total] += 1

if count == 0:
    print("NO STREAK")
else:
    print(count, longest)