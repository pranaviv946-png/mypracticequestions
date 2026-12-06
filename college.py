m = {"T":["Tea",10],"C":["Coffee",15],"S":["Samosa",12],"V":["Vada",8],"P":["Puff",20]}
c = {"T":0,"C":0,"S":0,"V":0,"P":0}
t = inv = 0

for i in input().split():
    i = i.upper()
    if i in m:
        c[i] += 1
        t += m[i][1]
    else:
        inv += 1

for i in "TCSVP":
    if c[i]:
        print(m[i][0], "x", c[i], "=", c[i]*m[i][1])

print("Invalid codes:", inv)
print("Total:", t)