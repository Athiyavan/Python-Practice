
t = int(input())

for _ in range(t):
    n = int(input())

    for d in range(1, 1000001):
        num = (n + d) % 1000000
        s = str(num).zfill(6)

        palindrome = True

        for i in range(3):
            if s[i] != s[5 - i]:
                palindrome = False
                break

        if palindrome:
            print(s, d)
            break
