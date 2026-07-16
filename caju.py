import sys
import time

start_time = time.perf_counter()

first_line = sys.stdin.readline().strip()
L, C, M, N = map(int, first_line.split())

grid = []
for _ in range(L):
    row = [int(num) for num in sys.stdin.readline().strip().split()]
    grid.append(row)

end_time = time.perf_counter()

print(f"successfully copied the massive text file after {end_time - start_time:.3f} seconds")

start_time = time.perf_counter()

most_seen = 0
for i in range(L - M + 1):
    print(f"still working x" + str(i) + "...")
    for j in range(C - N + 1):
        temp = sum(grid[b][a] for a in range(j, N+j) for b in range(i, M+i))
        # print("i = " + str(i) + ", j = " + str(j))
        # print(list(grid[b][a] for a in range(j, N+j) for b in range(i, M+i)))
        # print(temp)
        if temp > most_seen:
            most_seen = temp

end_time = time.perf_counter()

print(f"successfully found the answer after {end_time - start_time:.3f} seconds")

print(most_seen)