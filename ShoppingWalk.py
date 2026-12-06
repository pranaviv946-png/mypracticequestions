s = input()

types = set(s)
need = len(types)

seen = {}
left = 0
best_len = len(s)
best_start = 0

for right in range(len(s)):
    ch = s[right]
    seen[ch] = seen.get(ch, 0) + 1

    while len(seen) == need:
        length = right - left + 1

        if length < best_len:
            best_len = length
            best_start = left

        left_ch = s[left]
        seen[left_ch] -= 1

        if seen[left_ch] == 0:
            del seen[left_ch]

        left += 1

print(best_len, best_start + 1)
print(s[best_start:best_start + best_len])