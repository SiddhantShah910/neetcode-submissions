class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        temp1 = {}
        temp2 = {}
        for i in range(len(s)):
            if s[i] in temp1:
                temp1[s[i]] += 1
            else:
             temp1[s[i]] = 1
        for i in range(len(t)):
            if t[i] in temp2:
                temp2[t[i]] += 1
            else:
             temp2[t[i]] = 1
        
        if temp1 == temp2:
            return True
        else: return False