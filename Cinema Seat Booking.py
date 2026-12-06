r, s = map(int, input().split())
n = int(input())
a = [["."] * s for _ in range(r)]

for _ in range(n):
    x = input().split()
    if x[0] == "BOOK":
        i = ord(x[1]) - 65
        j = int(x[2]) - 1
        k = int(x[3])
        if j + k <= s and all(a[i][t] == "." for t in range(j, j + k)):
            for t in range(j, j + k):
                a[i][t] = "X"
            print("BOOKED")
        else:
            print("FAILED")
    else:
        k = int(x[1])
        f = 0
        for i in range(r):
            for j in range(s - k + 1):
                if all(a[i][t] == "." for t in range(j, j + k)):
                    for t in range(j, j + k):
                        a[i][t] = "X"
                    print("BEST")
                    f = 1
                    break
            if f:
                break
        if not f:
            print("HOUSEFULL")

for i in range(r):
    print(chr(65 + i), "".join(a[i]))