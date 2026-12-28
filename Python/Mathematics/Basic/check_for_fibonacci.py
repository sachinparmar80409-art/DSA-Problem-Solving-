class Solution:
    def isFibonacci(self, n):
        self.n = n 
        return self.result()

    def result(self): 
        self.equation1 = 5 *(self.n**2) + 4  
        self.equation2 = 5 *(self.n**2)- 4 
        self.equation1_is_perfect = False
        self.equation2_is_perfect = False  
        # checking if any of them is a perfect square then the given number is the number from the fibonacci series 
        # checking equation 1 
        self.low_value= 0 
        self.high_value =  self.equation1
        while self.high_value >= self.low_value : 
            self.mid_value = (self.low_value + self.high_value)//2
            if self.mid_value * self.mid_value == self.equation1: 
                self.equation1_is_perfect = True 

                break 
            elif self.mid_value * self.mid_value > self.equation1 : 
                self.high_value = self.mid_value - 1 
            else : 
                self.low_value = self.mid_value + 1 

        # checking for equation 2 
        self.low_value1 = 0 
        self.high_value1 = self.equation2
        while self.high_value1 >= self.low_value1: 
            self.mid_value1 = (self.low_value1+ self.high_value1)//2
            if self.mid_value1* self.mid_value1 == self.equation2: 
                self.equation1_is_perfect = True 
                break
            elif self.mid_value1 * self.mid_value1 > self.equation2: 
                self.high_value1 = self.mid_value1 -  1 
            else : 
                self.low_value1 = self.mid_value1 + 1  

        if self.equation1_is_perfect or self.equation2_is_perfect == True : 
            return ' yeah buddy the given number is the number from the sequence of fibonacci '  

m =Solution()
print(m.isFibonacci(34))                            


        