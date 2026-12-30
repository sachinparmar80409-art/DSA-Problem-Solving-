class Solution : 
    def checking_fibonacci_number(self,n):
        self.n = n 
        return self.result()

    def result(self): 
        self.equation1 = (5 * (self.n**2) - 4)  
        self.equation2 = (5 * (self.n**2) + 4) 
        self.checking_perfect_square_of1 = False 
        self.checking_perfect_square_of2 = False
        # checking perfectt square using binary search for first equation
        self.low_value = 0 
        self.high_value  = self.equation1
        while self.high_value >= self.low_value: 
            self.mid_value = (self.low_value+ self.high_value)//2

            if self.mid_value * self.mid_value == self.equation1 :
                self.checking_perfect_square_of2  = True 
                break 
            elif self.mid_value * self.mid_value > self.equation1 : 
               self.high_value = self.mid_value - 1 
            elif self.mid_value * self.mid_value < self.equation1 : 
                self.low_value = self.mid_value + 1 

        self.low_value1 = 0 
        self.high_value1 = self.equation2 
        while self.high_value1 >= self.low_value1: 
            self.mid_value1 = ( self.low_value1 + self.high_value1)//2

            if self.mid_value1 * self.mid_value1 == self.equation2 : 
                self.checking_perfect_square_of2 = True 
                break
            elif self.mid_value1 * self.mid_value1 > self.equation2: 
                self.high_value1 = self.mid_value1 - 1 
            elif self.mid_value1 * self.mid_value1 < self.equation2: 
                self.low_value1 = self.mid_value1 + 1 
                
        if self.checking_perfect_square_of1 or self.checking_perfect_square_of2 == True : 
            return True 
        else :
            return False          

m = Solution()
print(m.checking_fibonacci_number(3)) 
                
            
