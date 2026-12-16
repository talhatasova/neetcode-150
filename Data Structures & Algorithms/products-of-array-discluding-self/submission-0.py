class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        left_to_right = [1]
        right_to_left = [1]
        out = []
        for i, n in enumerate(nums[:-1]):
            left_to_right.append(left_to_right[i]*n)
        
        for i, n in enumerate(reversed(nums[1:])):
            right_to_left.append(right_to_left[i]*n)
            
        right_to_left = right_to_left[::-1]
        for i,j in zip(left_to_right, right_to_left):
            out.append(i*j)

        return out