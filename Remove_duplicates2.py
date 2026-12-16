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

        
a=Solution()
print(a.removeDuplicates([0,0,1,1,1,1,2,3,3]))