from collections import Counter, defaultdict, deque
import heapq
import math
import sys

sys.setrecursionlimit(10**6)


def solve():

  ids = {}

  while (line := sys.stdin.readline().strip()) != "":
      if line in ids:
        ids[line] += 1
      else:
        ids[line] = 0

  a = sorted(ids, key=ids.get, reverse=True)[:3]
  print(a)
  b = int(a[0]) * int(a[1]) * int(a[2])
  print(b)
  print("done")


def main():
  # Uncomment the lines below if the problem has multiple test cases
  # t = int(input())
  # for _ in range(t):
  #     solve()

  # Single test case
  solve()


if __name__ == "__main__":
  main()

