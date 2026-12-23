arr = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]

target = 100      # we have to find out the index of this parrticular number 

class Solution: 
    def finding_index(self,arr,target): 
        self.array = arr 
        self.target_value = target 
        return self.result()

    def result(self): 
          self.low_index = 0 
          self.high_index = len(self.array)-1  

          while self.low_index<= self.high_index: 
               self.mid_index = (self.low_index+ self.high_index)//2
               if self.array[self.mid_index]== self.target_value: 
                    return self.mid_index
               elif self.array[self.mid_index]>self.target_value: 
                    self.high_index = self.mid_index-1
               elif self.array[self.mid_index]<self.target_value: 
                    self.low_index = self.mid_index + 1 
             
          return 'target not able to find'  

object = Solution()
print(object.finding_index(arr,target))