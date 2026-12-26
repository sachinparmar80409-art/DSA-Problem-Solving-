class Solution:
    def sumSqEven(self, n: int) -> int:
        self.given_n = n
        return self.results()

    def results(self):
        self.result = 0
        for i in range(2, self.given_n + 1):
            if i % 2 == 0:
                self.result += i * i

        return self.result