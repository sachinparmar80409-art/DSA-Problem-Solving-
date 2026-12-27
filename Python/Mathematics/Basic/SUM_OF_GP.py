class Solution:
    def sumOfGP(self, n, a, r):
        self.n = n 
        self.a = a 
        self.r = r 
        return self.result()

    def result(self): 
        sum_of_Gp = (self.a) * ((self.r)**(self.n - 1))

        return sum_of_Gp

gp = Solution()
print(gp.sumOfGP(3,3,2))      

