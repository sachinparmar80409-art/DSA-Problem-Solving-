"""class Solution:
    def findSum(self, n):
        self.given_n = n
        return self.result()

    def result(self):
        self.array = []
        self.even_sum = 0
        self.odd_sum = 0

        for i in range(1, self.given_n + 1):
            if i % 2 == 0:
                self.even_sum = self.even_sum + i
            else:
                self.odd_sum = self.odd_sum + i

        self.array.append(self.odd_sum)
        self.array.append(self.even_sum)

        return self.array  """


# obj = Solution()
# print(obj.findSum(5))   


# first i tried to solve it by my own approach and i solve it also but gfg is not accepting it because of time limit exceeded so now i will follow the different approach and will try to solve it by that approach so lets do it 
# so i searched it how can we solve it on google and i dont ask it for the code i just asked it for what kind of other method we can use it to solve is any formula for solving it so it told me about the formula now i am going to implementing that formula by myself 


class Solution: 
    def findSum(self, n):
            self.given_n = n
            return self.result()

    def result(self): 
            self.array = []
            self.even_sum = 0
            self.odd_sum = 0

            self.even_numebr_count = self.given_n//2
            self.odd_number_count = (self.given_n + 1 )//2

            # now lets apply the formula

            self.odd_sum = (self.odd_number_count)**2 
            self.even_sum = self.even_numebr_count* (self.even_numebr_count + 1 )

            self.array.append(self.odd_sum)
            self.array.append(self.even_sum)

            return self.array    
          
obj = Solution()
print(obj.findSum(5)) 
