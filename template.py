from collections import Counter, defaultdict, deque
import heapq
import math
import sys

# Increase recursion depth for DFS/trees
sys.setrecursionlimit(10**6)


# Fast input reading
def input():
  return sys.stdin.readline().strip()


def solve():
  # Example: Read a single integer
  n = int(input())

  # Example: Read a list of space-separated integers
  arr = list(map(int, input().split()))

  # --- Core Logic ---
  result = sum(arr)

  print(result)


def main():
  # Uncomment the lines below if the problem has multiple test cases
  # t = int(input())
  # for _ in range(t):
  #     solve()

  # Single test case
  solve()


if __name__ == "__main__":
  main()

