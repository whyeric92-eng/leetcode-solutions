from collections import defaultdict
from typing import List

class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        hashtable = defaultdict(int)
        hashtable[0] = 1
        prefix = 0
        res = 0

        for num in nums:
            prefix += num
            target = prefix - k
            res += hashtable[target]
            hashtable[prefix] += 1

        return res

#这道题不可以用sliding window,因为元素可能是负数或者0
#巧妙运用hashtable来储存前面出现过多少次target,把时间复杂度降到O(n)
#核心是要边数边遍历 否则会出现最后来判断大小的情况