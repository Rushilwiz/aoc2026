from collections import Counter, defaultdict, deque
import heapq
import math
import sys

# Increase recursion depth for DFS/trees
sys.setrecursionlimit(10**6)

def input():
  return sys.stdin.readline().strip()

def solve(s):
  # s = input()
  # print("---")
  for i in range(1,len(s)+1):
    t = s
    m = s[:i]
    if i != 1: t += "?" * (i - (len(t) % i))
    # print(m,t,i)
    for j in range(0,len(t),i):
      u = t[j:j+i]
      o = ""
      for k in range(len(u)):
          # print(m[k],u[k])
          if m[k] == "?" or m[k] == u[k]:
              o += u[k]
          elif u[k] == "?":
              o += m[k]
          else:
              break
      if len(o) == i: m = o
      else: break
    else:
      print(s,i)
      return i


def main():
  out = 0

  while (line:=input())!="":
    out += solve(line)
  print(out) 
  # Single test case
  # Uncomment the lines below if the problem has multiple test cases
  #solve()


if __name__ == "__main__":
  main()

