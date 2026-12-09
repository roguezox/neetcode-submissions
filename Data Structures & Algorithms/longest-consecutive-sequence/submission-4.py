class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        seen = {}
        
        for i in nums:
            seen[i] = seen.get(i,0) + 1
        
        reslist = sorted(list(seen.keys()))
        print(reslist)
        length = 0
        curr = 0
        for i in range(1,len(reslist)):
            if reslist[i] == reslist[i-1] + 1:
                
                curr += 1
            else:
                length = max (curr, length)
                curr = 0
        length = max(length,curr)
        return length + 1

            