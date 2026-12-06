t = int(input())

for _ in range(t):
    s = input()
    a = list(s)

    i = len(a) - 2

    while i >= 0 and a[i] >= a[i+1]:
        i -= 1

    if i < 0:
        print("NO UPGRADE")
    else:
        j = len(a) - 1

        while a[j] <= a[i]:
            j -= 1

        a[i], a[j] = a[j], a[i]

        a[i+1:] = sorted(a[i+1:])

        new = "".join(a)

        print(new, int(new) - int(s))