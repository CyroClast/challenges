A, B = list(map(int, input().split()))
ans = None

# chute que mediana = A
C = 2*A - B
if C <= A:
    ans = C

# chute que mediana = B
C = 2*B - A
if B <= C and C < ans:
    ans = C

# chute que mediana = C
C = (A+B)/2
if C < ans:
    ans = C

print(ans)