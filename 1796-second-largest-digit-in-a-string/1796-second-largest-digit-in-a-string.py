import heapq

class Solution:

    def secondHighest(self, s: str) -> int:
           digits = {c for c in s if c.isdigit()}
           if len(digits) < 2:
               return -1

           return int(heapq.nlargest(2, digits)[1])