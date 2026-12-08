class Solution(object):
    def findMaxLength(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        prefix_sum = 0
        # Maps prefix_sum -> earliest index where this sum occurred
        first_occurrence = {0: -1}
        max_len = 0

        for idx, val in enumerate(nums):
            prefix_sum += 1 if val == 1 else -1

            if prefix_sum in first_occurrence:
                max_len = max(max_len, idx - first_occurrence[prefix_sum])
            else:
                first_occurrence[prefix_sum] = idx

        return max_len
        
        