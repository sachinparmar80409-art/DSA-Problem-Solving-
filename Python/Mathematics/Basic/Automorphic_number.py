class Solution:
    def isAutomorphic(self, n: int) -> str:
        self.n = n 
        self.original_n = n 
        return self.result()
    def result(self): 
        self.square = self.n ** 2 
        self.digit_count = 0 
        # for i in range(self.n): 
            # self.digit_count+=1 
        while self.n > 0 : 
            self.digit_count = self.digit_count + 1 
            self.n = self.n //10 

        self.digits = 10 ** self.digit_count
        self.last_digits = self.square % self.digits

        if self.original_n == self.last_digits: 
            return 'true' 
        else : 
            return 'false' 
c = Solution()
print(c.isAutomorphic(25))                