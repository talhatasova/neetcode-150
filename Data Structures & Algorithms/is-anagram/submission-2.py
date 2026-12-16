class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        chars = {}
        for c in s:
            chars[c] = chars.get(c,0) + 1

        for c in t:
            if c in chars and chars[c] > 0:
                chars[c] -= 1
            else:
                return False
        
        return all([c==0 for c in chars.values()])
