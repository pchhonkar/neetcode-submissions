class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        a= len(nums)
        b= set(nums)
        return a!=len(b)
            
        
        