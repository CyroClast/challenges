import sys

length = int(sys.stdin.readline())
nums = [int(num) for num in sys.stdin.readline().strip().split()]

looking_for = 0

rounds = 1
order = 1
last_pos = -1
while looking_for < length:
    print(nums)
    if nums.index(looking_for+1) > last_pos or len(nums) == 1:
        last_pos = nums.index(looking_for+1)
        nums.remove(looking_for+1)
    else:
        print("flip!")
        rounds += 1
        nums.reverse()
        last_pos = -1
        continue
    looking_for += 1
print(rounds)