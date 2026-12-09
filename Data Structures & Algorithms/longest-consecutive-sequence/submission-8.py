class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0 
        seen = set(nums)
   
        curr = 0 
        length = 0
        for num in seen:
            if (num -1) not in seen:
                curr = num
                streak = 1
                while (curr +1) in seen:
                    curr+=1
                    streak+=1
                length = max(streak, length)
        return length

            
            
