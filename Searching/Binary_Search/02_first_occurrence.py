
arr = [1, 2, 4, 4, 4, 4, 7, 9, 10]
target = 4

class Solution:
    def occurrence(self, arr, target):
        self.array = arr
        self.target_value = target

        return self.results()

    def results(self):
        self.low_index = 0
        self.high_index = len(self.array) - 1

        self.first_occurrence_index = -1

        while self.low_index <= self.high_index:

            self.mid_index = (self.low_index + self.high_index) // 2

            if self.array[self.mid_index] == self.target_value:

                self.first_occurrence_index = self.mid_index

                self.high_index = self.mid_index - 1

            elif self.array[self.mid_index] > self.target_value:

                self.high_index = self.mid_index - 1

            else:

                self.low_index = self.mid_index + 1

        return self.first_occurrence_index


obj = Solution()
print(obj.occurrence(arr, target))
