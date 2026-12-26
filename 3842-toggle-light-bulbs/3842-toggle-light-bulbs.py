class Solution:
    def toggleLightBulbs(self, bulbs: List[int]) -> List[int]:
        s = set()
        for b in bulbs:
            if b in s:
                s.remove(b)
            else:
                s.add(b)
        return sorted(s)