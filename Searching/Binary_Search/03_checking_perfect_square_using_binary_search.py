class Solution:
    
    def checking_perfect_square(self, n):
        self.given_n = n

    def result(self):

        self.low_value = 1
        self.high_value = self.given_n

        while self.low_value <= self.high_value:

            self.mid_value = (self.low_value + self.high_value) // 2

            if self.mid_value * self.mid_value == self.given_n:
                return 'yeah buddy the given number is the perfect square'

            elif self.mid_value * self.mid_value > self.given_n:
                self.high_value = self.mid_value - 1

            else:
                self.low_value = self.mid_value + 1

        return 'the given input is not the perfect square buddy '


obj = Solution()
obj.checking_perfect_square(36)
print(obj.result())