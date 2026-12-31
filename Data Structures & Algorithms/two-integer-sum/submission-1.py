class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # creating a dictionary 
        # key->num
        # value->corresponding index in nums
        map = {}
        for i in range(len(nums)):
            val = nums[i]
            map[val] = i

        for i in range(len(nums)):
            x = target - nums[i]
            if x in map:
                j = map[x]
                if j != i:
                    return [i, j]
                
       

                      

