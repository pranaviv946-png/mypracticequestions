days = [31,28,31,30,31,30,31,31,30,31,30,31]
week = ["Thursday","Friday","Saturday","Sunday","Monday","Tuesday","Wednesday"]

date = input().split("/")
d = int(date[0])
m = int(date[1])

if m < 1 or m > 12 or d < 1 or d > days[m-1]:
    print("Invalid Date")
else:
    total = d

    for i in range(m-1):
        total += days[i]

    day = week[(total-1) % 7]

    if day == "Saturday" or day == "Sunday":
        print(day, "Day", total, "Holiday")
    else:
        print(day, "Day", total, "Working")