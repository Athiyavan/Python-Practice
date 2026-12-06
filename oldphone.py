
msg = input().lower()

groups = ["abc", "def", "ghi", "jkl",
          "mno", "pqrs", "tuv", "wxyz"]

keypad = {}

for i in range(len(groups)):
    key = str(i + 2)

    for j in range(len(groups[i])):
        ch = groups[i][j]
        keypad[ch] = (key * (j + 1), key)

presses = []
total = 0
previous = ""

for ch in msg:

    if ch == " ":
        presses.append("0")
        total += 1
        previous = ""
    else:
        press, key = keypad[ch]
        presses.append(press)

        total += len(press)

        if previous != "" and previous == key:
            total += 2

        previous = key

print(*presses)
print(total)
