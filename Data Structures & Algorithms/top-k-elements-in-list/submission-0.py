class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        freqs = {}

        for n in nums:
            freqs[n] = freqs.get(n,0) + 1
        
        return [n for n, _ in sorted(freqs.items(), key=lambda x: x[1], reverse=True)[:k]]