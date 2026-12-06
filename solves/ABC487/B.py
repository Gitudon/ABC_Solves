from fractions import Fraction

A, B = map(int, input().split())
if 2 * A <= B:
    print(-1)
else:
    n = 1
    current = Fraction(A, 1)
    while current < Fraction(B, 1):
        n += 1
        current += Fraction(A, 2 ** (n - 1))
    print(n)
