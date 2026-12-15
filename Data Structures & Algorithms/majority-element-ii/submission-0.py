from collections import Counter
class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        count = Counter(nums)
        result = []
        for num,freq in count.items():
            if freq > len(nums) // 3:
                result.append(num)
        return result            
        