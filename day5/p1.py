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
  #print(f)

  possible = set()


  def operate(s,d,ops,poss):
    if d != 0 and s == 0:
      return
    
    if d == 3:
      poss.add(s)
      return

    if d == 0:
      for op in ops:
        operate(op(s),1,ops,poss)
    else:
      poss.add(s)
      for op in ops:
        operate(op(s),d+1,ops,poss)
  
  operate(0,0,f,possible)
  print(sum(possible))


def main():
  solve()


if __name__ == "__main__":
  main()

