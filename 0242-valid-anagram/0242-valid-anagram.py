class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        freq = {}
        freq2 = {}

        for x in s:
            freq[x] = freq.get(x, 0) + 1
        
        for x in t:
            freq2[x] = freq2.get(x, 0) + 1

        if len(s) != len(t):
            return False
        
        for key, value in freq.items():
            if value != freq2.get(key, 0):
                return False
        
        return True
