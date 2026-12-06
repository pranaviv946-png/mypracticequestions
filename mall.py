n = int(input())
d = {}
total = 0

for i in range(n):
    a, car, t = input().split()
    h, m = map(int, t.split(":"))
    time = h * 60 + m

    if a == "IN":
        if car in d:
            print(car, "ALREADY INSIDE")
        else:
            d[car] = time

    else:
        if car not in d:
            print(car, "NOT FOUND")
        else:
            stay = time - d[car]
            fee = 20 + ((stay - 1) // 60) * 10
            print(car, "paid", fee, "for", stay, "min")
            total += fee
            del d[car]

print("Still inside:", len(d))
print("Collected:", total)