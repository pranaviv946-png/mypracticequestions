n = int(input())
d = {}

for i in range(n):
    a = input().split()
    name = a[1]
    amount = int(a[-1])

    if a[0] == "OPEN":
        if name not in d and amount >= 500:
            d[name] = amount
            print(name, "OPENED", amount)
        else:
            print(name, "CANNOT OPEN")

    elif a[0] == "DEPOSIT":
        if name in d:
            d[name] += amount
            print(name, "BALANCE", d[name])
        else:
            print(name, "NO ACCOUNT")

    elif a[0] == "WITHDRAW":
        if name not in d:
            print(name, "NO ACCOUNT")
        elif d[name] - amount >= 500:
            d[name] -= amount
            print(name, "BALANCE", d[name])
        else:
            print(name, "INSUFFICIENT")

    elif a[0] == "TRANSFER":
        other = a[2]

        if name not in d:
            print(name, "NaO ACCOUNT")
        elif other not in d:
            print(other, "NO ACCOUNT")
        elif d[name] - amount >= 500:
            d[name] -= amount
            d[other] += amount
            print(name, "SENT", amount, "TO", other)
        else:
            print(name, "INSUFFICIENT")

for name in sorted(d):
    print(name, d[name])