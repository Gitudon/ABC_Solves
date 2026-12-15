N, Q = map(int, input().split())
A = list(map(int, input().split()))

C = [0] * (N + 1)
for i in range(N):
    # 1つ次は現在よりA[i]だけ大きい
    C[i + 1] = C[i] + A[i]

for _ in range(Q):
    query = list(map(int, input().split()))
    if query[0] == 1:
        x = query[1]
        C[x] = C[x] - A[x - 1] + A[x]
        A[x - 1], A[x] = A[x], A[x - 1]
    else:
        l, r = query[1], query[2]
        # l~rの和
        print(C[r] - C[l - 1])
