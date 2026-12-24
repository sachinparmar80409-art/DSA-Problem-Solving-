arr = [3, 7, 11, 15, 19, 23, 27, 31, 35, 39]
target = 27

class Solution: 
    def searching_particular_number_index(self,n,k): 
        self.arr = n 
        self.target_value = k
        return self.result()
    def result(self): 
        self.low_index = 0 
        self.high_index = len(self.arr)- 1 
        while self.low_index<= self.high_index: 
            self.mid_index = (self.low_index + self.high_index)//2

            if self.arr[self.mid_index]== self.target_value: 
                return f"the index for given number isP: {self.mid_index}"
            
            elif self.arr[self.mid_index]> self.target_value: 
                # we have to search in the left direction because it can not be in the right direction 
                self.high_index = self.mid_index - 1 
            else : 
                self.low_index = self.mid_index + 1 
        return ' the given index is not in this particular array buddy '    


obj = Solution()
print(obj.searching_particular_number_index(arr,target))    

# totally solved by myself without letting the help of anyone now first and second time i took help of gpt but this time i totally understand how the things are working here in the binary seach 
                


