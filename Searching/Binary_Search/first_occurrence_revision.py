arr = [1, 2, 4, 4, 4, 5, 7, 9]
target = 100

class Solution:
    def first_occurrence_element_index(self, arr, n):
        self.target_element = n
        self.array = arr
        return 'the given target is not in  the array '

    def result(self):
        self.low_index = 0
        self.high_index = len(self.array) - 1
        # self.return_index = -1

        while self.low_index <= self.high_index:
            self.mid_index = (self.low_index + self.high_index) // 2

            if self.array[self.mid_index] == self.target_element:
                self.return_index = self.mid_index
                self.high_index = self.mid_index - 1

            elif self.array[self.mid_index] > self.target_element:
                self.high_index = self.mid_index - 1

            else:
                self.low_index = self.mid_index + 1

        return f'the index is :{self.return_index}'


object = Solution()
print(object.first_occurrence_element_index(arr, target))