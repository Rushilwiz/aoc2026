from collections import Counter, defaultdict, deque
import heapq
import math
import sys

sys.setrecursionlimit(10**6)

s = 'roygbv'
c = {x:i for i,x in enumerate(s)}
l = len(s)

def input():
  return sys.stdin.readline().strip()

def length(n):
  d = i = 0
  
  for x in n:
      d += (x - i - 1) % l + 1
      i = x

  # print(c,n)
  print(d)

def solve():
  n = [c[x] for x in list(input())]
  cs = dict(Counter(n))
  d = i = 0
  while cs:
      a = max(list(cs), key=lambda x: (x-i-1)%l+1)
      print(s[a], end="")
      d += (a - i - 1) % l + 1
      i = a
      cs[a] -= 1
      if cs[a] == 0:
          cs.pop(a)
  print()
  print(d)

def main():
  solve()

if __name__ == "__main__":
  main()

