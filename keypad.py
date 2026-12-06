keys = {
    '2':'abc',
    '3':'def',
    '4':'ghi',
    '5':'jkl',
    '6':'mno',
    '7':'pqrs',
    '8':'tuv',
    '9':'wxyz'
}

msg = input()

ans = []
time = 0
last = ""

for ch in msg:

    if ch == " ":
        ans.append("0")
        time += 1
        last = "0"

    else:

        for key in keys:

            if ch in keys[key]:

                press = key * (keys[key].index(ch)+1)

                if last == key:
                    time += 2

                ans.append(press)
                time += len(press)
                last = key
                break

print(*ans)
print(time)