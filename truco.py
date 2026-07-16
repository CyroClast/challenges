import sys

rounds = int(sys.stdin.buffer.readline())

# print(adalberto)
# print(bernardete)

won_A = 0
won_B = 0

rank = [0, 8, 9, 10, 1, 2, 3, 4, 0, 0, 0, 6, 5, 7]

for i in range(rounds):
    stuff = sys.stdin.buffer.readline()
    numbers = list(map(int, stuff.split()))

    a = numbers[:3]
    b = numbers[3:]

    temp = (rank[a[0]] >= rank[b[0]]) + (rank[a[1]] >= rank[b[1]]) + (rank[a[2]] >= rank[b[2]])

    if temp >= 2:
        won_A += 1
    else:
        won_B += 1
    

print(f"{won_A} {won_B}")