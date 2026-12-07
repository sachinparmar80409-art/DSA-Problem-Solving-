class Solution:
    def findMean(self, arr):
        total_elements= 0 
        sum_of_elements = 0  
        for i in range(len(arr)): 
            total_elements +=1  
            sum_of_elements = sum_of_elements + arr[i]
            
        mean = sum_of_elements//total_elements 
        return mean 

obj = Solution()
obj.findMean([1, 3, 4, 2, 6, 5, 8, 7])
