l1 = list(map(int, input().split()))
l2 = list(map(int, input().split()))

result = []
for i in l1:
    result.append(i)
for i in l2:
    result.append(i)
print(result)

result1 = []
for _ in range(3):
    for i in l1:
        result1.append(i)
print(result1)
