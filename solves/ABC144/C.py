N = int(input())


def get_divisors(n: int) -> list[int]:
    divisors = []
    i = 1
    while i * i <= n:
        if n % i == 0:
            divisors.append(i)
            if i != n // i:
                divisors.append(n // i)
        i += 1
    return sorted(divisors)


ans = 10**15
divisors = get_divisors(N)
D = len(divisors)
for i in range(D // 2):
    ans = min(ans, (divisors[i] + divisors[-(i + 1)] - 2))
if D % 2 == 1:
    ans = min(ans, 2 * (divisors[D // 2] - 1))
print(ans)
