n = int(input())

topper = ""
high = -1

for i in range(n):
    data = input().split()
    name = data[0]
    a = list(map(int, data[1:]))

    fail = 0

    for j in range(5):
        if a[j] < 35:
            fail += 1

    result = "FAIL"

    if fail == 0:
        result = "PASS"

    elif fail == 1:
        for j in range(5):
            if a[j] >= 30 and a[j] < 35:
                a[j] = 35
                result = "PASS (Grace)"

    total = sum(a)

    if result != "FAIL":
        if total > high:
            high = total
            topper = name

    print(name + ": Total", str(total) + ",", result)

if topper == "":
    print("Topper: none")
else:
    print("Topper:", topper)