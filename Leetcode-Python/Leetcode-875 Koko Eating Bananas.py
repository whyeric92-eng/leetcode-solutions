class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        def judge(k):
            res = 0
            for pile in piles:
                res = res + (pile-1)//k + 1
            return res <= h
        if h == len(piles):
            return max(piles)
        left = 0
        right = max(piles)
        while left < right:
            res = (left + right) // 2
            if res == 0:
                return 1
            if judge(res):
                right = res
            else:
                left = res + 1
        return left

#binary search
#此时时间复杂度就是多项式时间了，不是伪多项式

class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        def judge(k):
            return sum((pile - 1) // k + 1 for pile in piles) <= h

        left, right = 1, max(piles)

        while left < right:
            mid = (left + right) // 2
            if judge(mid):
                right = mid
            else:
                left = mid + 1

        return left