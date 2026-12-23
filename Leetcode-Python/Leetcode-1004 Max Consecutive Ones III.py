from collections import defaultdict
class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        count = defaultdict(int)
        left = 0
        count[nums[left]] = 1 if nums[0] == 1 else 0
        res = 0
        if k != 0 or nums[left] == 1:
            res = 1
        for right in range(1, len(nums)):
            count[nums[right]] += 1
            while right - left + 1 > k + count[1]:
                count[nums[left]] -= 1
                left += 1
            res = max(res, right - left + 1)
        return res
#可以优化 不需要hashtable

class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        left = zeros = res = 0

        for right, num in enumerate(nums):
            if num == 0:
                zeros += 1

            while zeros > k:
                if nums[left] == 0:
                    zeros -= 1
                left += 1

            res = max(res, right - left + 1)

        return res