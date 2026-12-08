class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        temp = Counter(s1)
        k = len(s1)
        window_count = Counter(s2[:k])
        if len(s1) > len(s2):
            return False
        if temp == window_count:
            return True
        for i in range(k, len(s2)):
            start_char = s2[i - k]
            new_char = s2[i]

            window_count[new_char] += 1
            window_count[start_char] -= 1

            if window_count[start_char] == 0:
                del window_count[start_char]

            if window_count == temp:
                return True
        return False

