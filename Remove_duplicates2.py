class Solution:
    def removeDuplicates(self, nums):
        
        l=0
        d={}
        while l<len(nums):
            
            d[nums[l]]=d.get(nums[l],0)+1
            
            if d[nums[l]]>2:
                nums.pop(l)
                
            else:
                l+=1
        return nums

        
        