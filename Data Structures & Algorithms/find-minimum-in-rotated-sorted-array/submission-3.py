class Solution:
    def findMin(self, nums: List[int]) -> int:
        L,R = 0,len(nums)-1
        while L<R:
            mid = L + (R-L)//2
            if nums[mid] > nums[L] and nums[mid] > nums[R]:
                L = mid
            elif nums[mid] < nums[L] and nums[mid] < nums[R]:
                R = mid
            elif nums[mid] > nums[L] and nums[mid] < nums[R]:
                return nums[0]
            elif nums[mid] == nums[L] or nums[mid] == nums[R]:
                return min(nums[L],nums[R])
        
        return nums[0]