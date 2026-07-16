N = int(input())

grid2 = [[0]*N for _ in range(N)]
grid5 = [[0]*N for _ in range(N)]
has_0 = False

for _ in range(N):
    row = list(map(int, input().split()))
    for num in row:
        if num == 0:
            has_0 = True

        temp = num
        while temp % 2 == 0:
            grid2[i][j] += 1
            temp //= 2

        temp = num
        while temp % 5 == 0:
            grid5[i][j] += 1
            temp //= 5

dp2 = [[0]*N for _ in range(N)]
for i in range(N):
    for j in range(N):
        if i == 0 and j == 0:
            dp2[i][j] = grid2[i][j]
        elif i == 0:
            dp2[i][j] = dp2[i][j-1] + grid2[i][j]
        elif j == 0:
            dp2[i][j] = dp2[i-1][j] + grid2[i][j]
        else:
            dp2[i][j] = min(dp2[i-1][j], dp2[i][j-1]) + grid2[i][j]

dp5 = [[0]*N for _ in range(N)]
for i in range(N):
    for j in range(N):
        if i == 0 and j == 0:
            dp5[i][j] = grid5[i][j]
        elif i == 0:
            dp5[i][j] = dp5[i][j-1] + grid5[i][j]
        elif j == 0:
            dp5[i][j] = dp5[i-1][j] + grid5[i][j]
        else:
            dp5[i][j] = min(dp5[i-1][j], dp5[i][j-1]) + grid5[i][j]

ans = min(dp2[N-1][N-1], dp5[N-1][N-1])

if ans == 0 and has_0 == True:
    print(1)
else
    print(ans)