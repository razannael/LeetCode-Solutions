class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        hashDict = defaultdict(set)
        for k, v in mappings:
            hashDict[k].add(v)
        
        for i in range(len(s)-len(sub)+1):
            canReplace = True

            for j in range(len(sub)):
                if s[i+j] != sub[j]:
                    if s[i+j] not in hashDict[sub[j]]:
                        canReplace = False
                        break
            
            if canReplace:
                return True
        
        return False