S = input()
T = input()
U = input()

ans = "No"
for s in S:
    for t in T:
        if s + t == U:
            ans = "Yes"
print(ans)
