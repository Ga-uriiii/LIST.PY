A = list(map(int, input().split()))
B = int(input())
newA = []
for i in A:
    newA.append(i + B)
print(newA)
