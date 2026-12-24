from collections import defaultdict
class Solution:
    def subarraysDivByK(self, nums: list[int], k: int) -> int:
        count = defaultdict(int)
        count[0] = 1
        temp = 0
        res = 0
        for num in nums:
            temp = (temp+num%k)%k
            res += count[temp]
            count[temp] += 1
        return res