
"""

Input: nums = [2,7,11,15], target = 9
Output: [0,1]
Explanation: Because nums[0] + nums[1] == 9, we return [0, 1].

"""

class Solution:
    def twoSum(self, nums, target):
        for i in range(len(nums)):
            for j in range(i+1,len(nums)):
                if nums[i]+nums[j]==target:
                    return [i,j]
        return []
                
                
sol=Solution()
print(sol.twoSum(nums=(2,7,11,15),target=9))                
print(sol.twoSum(nums=(3,2,4),target=6))  

