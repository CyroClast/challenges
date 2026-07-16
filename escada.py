# n*p + range = total
import sys
ignore_first_line = sys.stdin.readline()

pillars = [int(num) for num in sys.stdin.readline().strip().split()]

# n + (n+1) + (n+2) + (n+3) + ... + (n+p-1)
# n*p + (p-1)*(p)/2 = total
# n = (total - that)/p

p = len(pillars)
total = sum(k for k in pillars)
n = (total - ((p-1)*p/2))/p
# print(n)

if n.is_integer() == True:
    change = [(n+i) - pillars[i] for i in range(p)]
    absolute = sum(abs(k) for k in change)
    print(int(absolute/2))
else:
    print(-1)