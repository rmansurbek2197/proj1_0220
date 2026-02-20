# 1
n = int(input())
s = 0
for i in range(1, n + 1):
    if i % 2 == 0:
        s += i * i
print(s)

# 2
n = int(input())
p = 1
for i in range(1, n + 1):
    if i % 3 == 0:
        p *= i
print(p)

# 3
n = int(input())
count = 0
for i in range(1, n + 1):
    if i % 4 != 0:
        count += 1
print(count)

# 4
n = int(input())
total = 0
for i in range(1, n + 1):
    total += i
print(total)
print(total / n if n != 0 else 0)

# 5
n = int(input())
for i in range(1, n + 1):
    print(i, i ** 2, i ** 3)
