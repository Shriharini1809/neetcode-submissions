class Solution:
    def printSubsets(self,nums,current,list1,i):
        if i == len(nums):
            list1.append(current[:])
            return
        
        current.append(nums[i])
        self.printSubsets(nums,current,list1,i+1)

        current.pop()
        self.printSubsets(nums,current,list1,i+1)


    def subsets(self, nums: List[int]) -> List[List[int]]:
        list1 = []
        current = []
        self.printSubsets(nums,current,list1,0)
        return list1