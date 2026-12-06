
s = input()

max_len = 0
current = 0
start = 0
best_start = 0

for i in range(len(s)):
    if s[i] == '0':
        if current == 0:
            start = i + 1

        current += 1

        if current > max_len:
            max_len = current
            best_start = start
    else:
        current = 0

if max_len == 0:
    print("ALL LIT")
else:
    print(max_len, best_start)
