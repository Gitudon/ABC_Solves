N, M = map(int, input().split())
A = list(map(int, input().split()))
players = [0] * 101
for a in A:
    players[a] = 1
for _ in range(M):
    X, Y = map(int, input().split())
    players[X] = 0
    players[Y] = 1
for i in range(101):
    if players[i] == 1:
        print(i, end=" ")
