S = input()
s_set = set()
for s in S:
    s_set.add(s)
ans = ""
for s in s_set:
    ans += s
print(ans)
