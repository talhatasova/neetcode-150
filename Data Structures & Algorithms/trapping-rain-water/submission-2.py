class Solution:
    def trap(self, height: List[int]) -> int:
        max_l = []
        for h in height:
            max_l.append(max(h,max_l[-1] if max_l else 0))
        max_r = []
        for h in height[::-1]:
            max_r.append(max(h,max_r[-1] if max_r else 0))
        max_r.reverse()

        return sum([max(min(i,j)-height[idx],0) for idx,(i,j) in enumerate(zip(max_l,max_r))])