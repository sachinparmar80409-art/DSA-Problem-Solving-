#first i tried to solve this problem by my own logic without getting the help of anybody then this is my solution: 
class Solution:
    def getSmallestDivNum(self, n):
        self.n = n
        return self.Result()

    def Result(self):
        candidate = self.n

        while True:
            divisible = True

            for i in range(1, self.n + 1):
                if candidate % i != 0:
                    divisible = False
                    break

            if divisible:
                return candidate

            candidate += self.n


s = Solution()
print(s.getSmallestDivNum(6))            
