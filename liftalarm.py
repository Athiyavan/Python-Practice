
capacity = int(input())
n = int(input())
weights = list(map(int, input().split()))

total = 0
count = 0

for w in weights:
    if total + w <= capacity:
        total += w
        count += 1
    else:
        break

if count == n:
    print("ALL IN", total)
else:
    print(count, total, "WAITING", n - count)
