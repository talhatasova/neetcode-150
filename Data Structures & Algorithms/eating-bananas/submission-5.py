class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        k_min, k_max = 0, max(piles)

        def hours(k:int) -> int:
            return sum(-(-p//k) for p in piles)

        while k_min < k_max - 1:
            k_mid = k_min + (k_max-k_min)//2
            h_mid = hours(k_mid)
            if h_mid <= h:
                k_max = k_mid
            else:
                k_min = k_mid

        return k_max