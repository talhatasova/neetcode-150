class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numsSet = set(nums)
        longest = 0
        for n in numsSet:
            if n-1 not in numsSet:
                cur = 0
                while n+cur in numsSet:
                    cur += 1
                longest = max(longest,cur)
        return longest