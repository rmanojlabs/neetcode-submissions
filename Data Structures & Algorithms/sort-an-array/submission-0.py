class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        made_a_swap = True
        while made_a_swap:
            made_a_swap = False
            for i in range(1,len(nums)):
                if nums[i-1] > nums[i]:
                    made_a_swap = True
                    nums[i-1], nums[i] = nums[i], nums[i-1]
        return nums