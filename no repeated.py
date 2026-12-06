n = int(input())
songs = input().split()

d = {}
left = 0
start = 0
length = 0

for right in range(n):
    s = songs[right].lower()

    while s in d:
        del d[songs[left].lower()]
        left += 1

    d[s] = 1

    if right - left + 1 > length:
        length = right - left + 1
        start = left

print(length)
print(*songs[start:start + length])