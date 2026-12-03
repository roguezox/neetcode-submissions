class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1)>len(s2): return False
        s1c, s2c = {}, {}
        for i in range(len(s1)):
            s1c[s1[i]] = s1c.get(s1[i],0) + 1
            s2c[s2[i]] = s2c.get (s2[i],0) +1
        if s1c == s2c:
            return True
        l = 0 
        for r in range(len(s1),len(s2)):
            s2c[s2[r]] = s2c.get(s2[r],0) + 1
            
            s2c[s2[l]] -= 1
            if s2c[s2[l]] ==0:
                del s2c[s2[l]]
            l+=1
            if s1c==s2c:
                return True
        return False

