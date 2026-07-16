from sys import stdin

R, C = map(int, stdin.readline().split())
grid = [stdin.readline().strip() for _ in range(R)]

visited = [[False] * C for _ in range(R)]
total_sheep = 0
total_wolves = 0

for i in range(R):
    for j in range(C):
        if grid[i][j] != '#' and not visited[i][j]:
            # manual queue as list (fuck deque)
            queue = [(i, j)]
            visited[i][j] = True
            sheep = 0
            wolves = 0
            touches_border = False
            
            idx = 0
            while idx < len(queue):
                x, y = queue[idx]
                idx += 1
                
                if grid[x][y] == 'k':
                    sheep += 1
                elif grid[x][y] == 'v':
                    wolves += 1
                
                if x == 0 or x == R-1 or y == 0 or y == C-1:
                    touches_border = True
                
                # up, down, left, right
                if x > 0 and not visited[x-1][y] and grid[x-1][y] != '#':
                    visited[x-1][y] = True
                    queue.append((x-1, y))
                if x < R-1 and not visited[x+1][y] and grid[x+1][y] != '#':
                    visited[x+1][y] = True
                    queue.append((x+1, y))
                if y > 0 and not visited[x][y-1] and grid[x][y-1] != '#':
                    visited[x][y-1] = True
                    queue.append((x, y-1))
                if y < C-1 and not visited[x][y+1] and grid[x][y+1] != '#':
                    visited[x][y+1] = True
                    queue.append((x, y+1))
            
            if not touches_border:
                if sheep > wolves:
                    total_sheep += sheep
                else:
                    total_wolves += wolves

print(total_sheep, total_wolves)