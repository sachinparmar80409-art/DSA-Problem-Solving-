# We are given numbers from 1 to n, and each number appears twice.
# In the worst case, we can pick all n unique numbers first.
# The next pick is guaranteed to be a repeating number.
# Therefore, the maximum number of picks required is n + 1.

class Solution:
    def find (self, n):
        self.n = n 
        return self.result()
    def result(self): 
        max_number_repeat = self.n + 1 
        return max_number_repeat    

# O = Solution()
# print(O.find(4)) 
        