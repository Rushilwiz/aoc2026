from collections import Counter, defaultdict, deque
import heapq
import math
import sys

sys.setrecursionlimit(10**6)


def input():
  return sys.stdin.readline().strip()


def solve():
  m = []
  while line := input():
      m.append(int(line.translate(str.maketrans("#.","10")),2))
  
  t = 0
  for i in range (len(m)):
      for j in range(i+1,len(m)):
        r = m[i] & m[j]
        t += (r & (r >> (j - i))).bit_count()
  
  print(t)

def main():
  #t = int(input())
  #for _ in range(t):
  #    solve()

  # Single test case
  solve()


if __name__ == "__main__":
  main()

