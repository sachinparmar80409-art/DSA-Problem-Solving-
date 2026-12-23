
# Given a sorted array of distinct integers and a target k,
# return the index of k. If it doesn't exist, return -1.

arr = [2, 5, 8, 12, 16, 23, 38, 56]
k = 23

# Output: 5

class Solution:

    def index_of_k(self, arr, k):
        self.array = arr
        self.k_value = k

        return self.results()

    def results(self):

        self.low_index = 0
        self.high_index = len(self.array) - 1

        while self.low_index <= self.high_index:

            self.mid_index = (self.low_index + self.high_index) // 2

            if self.array[self.mid_index] == self.k_value:
                return self.mid_index

            elif self.array[self.mid_index] < self.k_value:
                self.low_index = self.mid_index + 1

            elif self.array[self.mid_index] > self.k_value:
                self.high_index = self.mid_index - 1

        return -1


obj = Solution()
print(obj.index_of_k(arr, k))
