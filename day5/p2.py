from collections import Counter, defaultdict, deque
import heapq
import math
import sys
from functools import partial

# Increase recursion depth for DFS/trees
sys.setrecursionlimit(10**6)


# Fast input reading
def input():
  return sys.stdin.readline().strip()


def app(s,i):
    return int(str(s) + str(i))

def bksp(s):
    return math.floor(s / 10)

def octal(s):
    return int(str(oct(s))[2:])

def mult(s,i):
    return s*i

def div(s,i):
    return math.floor(s / i)

def repl(s,a,b):
    return int(str(s).replace(str(a),str(b)))

def solve():
  o = [b.strip("[]") for b in input().split(" ")]
  f = []

  #print(o)

  for b in o:
    match b:
        case "oct":
            f.append(octal)
        case "bksp":
            f.append(bksp)
        case s if "->" in s:
            ar = b.split("->")
            f.append(partial(repl,a=int(ar[0]),b=int(ar[1])))
        case s if s[0] == "/":
            f.append(partial(div,i=int(b[1:])))
        case s if s[0] == "*":
            f.append(partial(mult, i=int(b[1:])))
        case _:
            f.append(partial(app, i=int(b)))

  f = tuple(f)
  visited = {0}
  queue = deque([0])
  reachable = set()

  while queue:
    cur = queue.popleft()
    for op in f:
      nxt = op(cur)
      if nxt > 9999: nxt = cur
      if nxt not in visited:
        visited.add(nxt)
        reachable.add(nxt)
        queue.append(nxt)
  
  print(sum(reachable))


def main():
  solve()


if __name__ == "__main__":
  main()

