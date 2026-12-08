
# Problem: Find the middle value among three given numbers.
#
# Approach:
# I divided the problem into two main cases.
#
# Case 1: When a is smaller than b.
# I compare a and b with c to identify the middle value.
#
# Case 2: When a is greater than or equal to b.
# I again compare the three numbers to find the middle value.
#
# By handling these two cases separately, I can find the middle
# value without sorting the numbers.
#
# Time Complexity: O(1)
# Space Complexity: O(1)

class Solution:
    def middle(self, a, b, c):
        self.number_a = a
        self.number_b = b
        self.number_c = c

        return self.middle_value()

    def middle_value(self):
        if self.number_a < self.number_b:
            if self.number_b < self.number_c:
                return self.number_b
            elif self.number_a < self.number_c:
                return self.number_c
            else:
                return self.number_a

        else:
            if self.number_a < self.number_c:
                return self.number_a
            elif self.number_b < self.number_c:
                return self.number_c
            else:
                return self.number_b
