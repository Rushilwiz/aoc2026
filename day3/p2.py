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
    m.append([0 if i == '.' else 1 for i in line])
  
  t = 0

  h = len(m)
  w = len(m[0])

  for r in range(h):
      for c in range(w):
          if not m[r][c]:
            continue
          for s in range(r,h):
              for d in range(w):
                  if not m[s][d] or c==d:
                    continue
                  xo = c-d
                  yo = s-r
                  sign = xo//abs(xo)
                  r2, c2 = r + abs(xo), c + sign * yo
                  s2, d2 = s + abs(xo), d + sign * yo
                  if 0 <= r2 < h and 0 <= s2 < h and 0 <= c2 < w and 0 <= d2 < w:
                    if m[r2][c2] and m[s2][d2]:
                      t += 1

  print(t//2)

def main():
  #t = int(input())
  #for _ in range(t):
  #    solve()

  # Single test case
  solve()


if __name__ == "__main__":
  main()

