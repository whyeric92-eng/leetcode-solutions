class Solution(object):
    def longestConsecutive(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        res=0
        hashtable=set(nums)
        for num in hashtable:
#关键点是遍历hashtable而不是nums,因为这样可以很有效地去重
            if (num-1) not in hashtable:
                cur=num
                cur_res=1
                while (cur+1) in hashtable:
                    cur_res+=1
                    cur+=1
                res=max(res,cur_res)
        return res


class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        count = {}
        res = 0

        for num in nums:
            if num in count:
                continue

            left = count.get(num - 1, 0)
            right = count.get(num + 1, 0)
            length = left + right + 1

            count[num] = length
            count[num - left] = length
            count[num + right] = length

            res = max(res, length)

        return res
#可以不用管中间的hash值 只关注端点hash值update，可以把时间复杂度从N方降至N