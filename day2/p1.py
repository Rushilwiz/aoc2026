from collections import Counter, defaultdict, deque
import heapq
import math
import sys

sys.setrecursionlimit(10**6)

s = 'roygbv'

def input():
  return sys.stdin.readline().strip()

def solve():
  c = {x:i for i,x in enumerate(s)}
  n = [c[x] for x in list(input())]
  l = len(s)
  d = i = 0
  
  for x in n:
      d += (x - i - 1) % l + 1
      i = x

  # print(c,n)
  print(d)

def main():
  solve()

if __name__ == "__main__":
  main()

