import sys

text = sys.stdin.read().strip().split()

it = iter(text)
num_rooms = int(next(it))
num_edges = int(next(it))
room_times = [int(next(it)) for _ in range(num_rooms)]

graph = [[] for _ in range(num_rooms)]
incoming = [[] for _ in range(num_rooms)]
for _ in range(num_edges):
    u = int(next(it)) - 1
    v = int(next(it)) - 1
    travel_time = int(next(it))
    graph[u].append((v, travel_time))
    incoming[v].append((u, travel_time))

best_cycle = 10**18
for start in range(num_rooms):
    if not incoming[start]:
        continue

    dist = [10**18] * num_rooms
    used = [False] * num_rooms
    dist[start] = 0

    for _ in range(num_rooms):
        node = -1
        node_cost = 10**18
        for i in range(num_rooms):
            if not used[i] and dist[i] < node_cost:
                node = i
                node_cost = dist[i]
        if node == -1:
            break

        used[node] = True
        for neighbor, travel_time in graph[node]:
            new_cost = dist[node] + travel_time + room_times[neighbor]
            if new_cost < dist[neighbor]:
                dist[neighbor] = new_cost

    for prev, travel_time in incoming[start]:
        if prev == start:
            continue
        if dist[prev] == 10**18:
            continue
        cycle_cost = room_times[start] + dist[prev] + travel_time
        if cycle_cost < best_cycle:
            best_cycle = cycle_cost

print(best_cycle)
