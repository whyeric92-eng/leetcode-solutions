class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:
        n = len(nums)
        dp = [1] * n

        for i in range(1, n):
            for j in range(i):
                if nums[i] > nums[j]:
                    dp[i] = max(dp[i], dp[j] + 1)

        return max(dp)

#dp[i] 表示以 nums[i] 结尾的最长严格递增子序列的长度。


class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:

        def binaryfind(tails, x):
            left = 0
            right = len(tails) - 1

            while left < right:
                mid = (left + right) // 2
                if tails[mid] >= x:
                    right = mid
                else:
                    left = mid + 1

            return left

        tails = [nums[0]]
        for num in nums:
            if num > tails[-1]:
                tails.append(num)
            else:
                index = binaryfind(tails, num)
                tails[index] = num
            
        return len(tails)

#这个解法是 greedy + binary search
#这个greedy很难想, 用的是tails, tails[i]表示当前长度为i+1的子串,结尾最小的数字是多少, 然后遍历过程中不断更新
#具体的更新方法就是找到tails中刚好等于这个, 或第一个比这个大的数字, 然后更新