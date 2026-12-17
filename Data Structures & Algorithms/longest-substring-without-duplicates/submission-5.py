class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        stack = []
        L, R = 0, 0
        max_len = 0

        for char in s:
            if char not in stack:
                stack.append(char)
                R += 1
                max_len = max(max_len, len(stack))
            else:
                stack.append(char)
                i = stack.index(char)
                L += i+1
                stack = stack[i+1:]
        
        return max_len