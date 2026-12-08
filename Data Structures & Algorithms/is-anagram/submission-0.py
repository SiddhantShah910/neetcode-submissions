class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        temp = {}
        temp2 = {}
        for i in s:
            if i not in temp:
                temp[i] = 1
            temp[i] += 1
        for i in t:
            if i not in temp2:
                temp2[i] = 1
            temp2[i] += 1   
        return temp == temp2
            