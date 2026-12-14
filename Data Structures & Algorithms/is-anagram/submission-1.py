class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        smap = {}
        tmap = {}

        for x in s:
            smap[x] = smap.get(x, 0) + 1
        for y in t:
            tmap[y] = tmap.get(y, 0) + 1
        
        if smap == tmap:
            return True
        else:
            return False
 