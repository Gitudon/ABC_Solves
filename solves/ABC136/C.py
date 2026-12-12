N = int(input())
H = list(map(int, input().split()))

ans = "Yes"
# 逆から調整する
for i in range(N - 2, -1, -1):
    if H[i] > H[i + 1] + 1:
        ans = "No"
    elif H[i] == H[i + 1] + 1:
        H[i] -= 1
print(ans)
