class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        stack = []
        max_len = 0

        for char in s:
            if char not in stack:
                stack.append(char)
                max_len = max(max_len, len(stack))
            else:
                stack.append(char)
                i = stack.index(char)
                stack = stack[i+1:]
        
        return max_len