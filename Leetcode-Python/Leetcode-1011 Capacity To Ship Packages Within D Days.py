class Solution:
    def shipWithinDays(self, weights: list[int], days: int) -> int:
        def judge(weights, days, c):
            res = 1
            cap = c
            for w in weights:
                if w > cap:
                    res += 1
                    cap = c - w
                else:
                    cap -= w
            return res <= days
        left = max(weights)
        right = sum(weights)
        while left < right:
            temp = (left + right)//2
            if judge(weights, days, temp):
                right = temp
            else:
                left = temp + 1
        return left