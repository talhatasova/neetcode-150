class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)
        out = []
        for i,n in enumerate(nums):
            if i > 0 and n == nums[i - 1]:
                continue
            l,r = i+1,len(nums)-1
            while l<r:
                cur = nums[l]+nums[r]
                if cur < -n:
                    l += 1
                elif cur > -n:
                    r -= 1
                else:
                    out.append([n,nums[l],nums[r]])
                    while l<len(nums) and nums[l] == out[-1][1]:
                        l += 1
                    while r>0 and nums[r] == out[-1][2]:
                        r -= 1
        
        return out