N = int(input())
A = list(map(int, input().split()))
B = list(map(int, input().split()))

idx = -1
for i in range(N):
    if A[i] > B[i]:
        idx = i
        break

W = [0] * N
if idx == -1:
    print("No")
else:
    for j in range(N):
        if j == i:
            W[j] = 10**18
        else:
            W[j] = 1
    print("Yes")
    print(*W)
