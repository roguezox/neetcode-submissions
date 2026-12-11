class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        seen = {}
        half = len(nums) / 2
        for num in nums:
            seen[num] = seen.get(num,0) + 1
        for i in seen:
            if seen[i] > half:
                return i
        return False