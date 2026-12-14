class Solution:
    def gcd(self, arr: list[int]) -> int:
        self.arr = arr
        return self.result()

    def result(self):
        self.list_for_factors = []

        for j in range(1, self.arr[0] + 1):

            if self.arr[0] % j == 0:

                for i in self.arr:
                    if i % j != 0:
                        break
                else:
                    self.list_for_factors.append(j)

        return max(self.list_for_factors)
