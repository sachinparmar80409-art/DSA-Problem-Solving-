class Solution:
    def sumSqEven(self, n: int) -> int:
        self.n = n 
        return self.result()
    def result(self): 
        sum_ = 0 
        square = 0 
        for i in range(self.n): 
            sum_ = sum_ + 2 
            square = square + sum_**2

        return square

m = Solution()
print(m.sumSqEven(3) )            
        