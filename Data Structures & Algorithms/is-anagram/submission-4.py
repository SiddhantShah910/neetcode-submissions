class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        temp = {}
        temp2 = {}
        for i in s:
            if i in temp:
                temp[i] += 1
            else:
                temp[i] = 1
        for i in t:
            if i in temp2:
                temp2[i] += 1
            else:
                temp2[i] = 1
        if sorted(temp.items()) == sorted(temp2.items()):
            return True
        return False