class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        days = [0] * len(temperatures)
        for i, t in enumerate(temperatures):
            if not stack:
                stack.append((i, t))
            while stack and t > stack[-1][1]:
                past_day_index, _ = stack.pop()
                days[past_day_index] = i - past_day_index
            stack.append((i, t))
        return days