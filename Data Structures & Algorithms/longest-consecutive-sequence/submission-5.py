class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums: return 0
        long_seq = 1
        max_seq = 1
        sortedNums = sorted(set(nums))
        for i in range(1, len(sortedNums)):
            if sortedNums[i] == sortedNums[i - 1] + 1:
                long_seq += 1
            else:
                long_seq = 1
            max_seq = max(max_seq, long_seq)

        return max_seq
	