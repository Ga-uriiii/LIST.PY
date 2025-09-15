A1 = list(map(int, input().split()))
A2 = list(map(int, input().split()))
res = []
for i in range(len(A1)):
    res.append(A1[i] + A2[i])
print(res)
