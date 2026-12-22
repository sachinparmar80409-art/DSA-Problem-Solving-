
# Given a number n, find the floor of cube root of n.

# class Solution:
#     def cubeRoot(self, n: int) -> int:
#         self.n = n 
#         return self.results()
#     def results(self): 
#         # cube_value = 3
#         for i in range(1,self.n+1):
#             if i*i*i == self.n : 
#                 print(i)
                
#             else : 
#                 pass 
                       
# s = Solution()
# s.cubeRoot(8) 

# first i tried to solved it bymyself and i solved it also but GFG is not accepting it because of time complexity 
# chatgpt told me to solve it by using binary search so lets solve it by using binary search i am solving it bymyself i am not getting the help of chatgpt it just helped me to understand the approach  . ( thanks to gpt ) 


class Solution: 
    def cubeRoot(self, n: int) -> int:
        self.n = n
        print(self.Binary_search())

    def Binary_search(self):
        self.low = 1
        self.high = self.n
        self.ans = 0

        while self.low <= self.high:

            self.mid = (self.low + self.high) // 2

            if self.mid * self.mid * self.mid == self.n:
                return self.mid

            elif self.mid * self.mid * self.mid < self.n:
                self.ans = self.mid
                self.low = self.mid + 1

            else:
                self.high = self.mid - 1

        print(self.ans)

s = Solution()
s.cubeRoot(8)    
