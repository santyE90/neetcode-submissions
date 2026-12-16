class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l, r = 0, 0 
        hashset = set()
        currmax = 0

        while r < len(s):
            if s[r] not in hashset:
                hashset.add(s[r])
                length = r - l + 1
                currmax = max(currmax, length)
                r += 1
            else:
                hashset.remove(s[l])
                l += 1

        return currmax