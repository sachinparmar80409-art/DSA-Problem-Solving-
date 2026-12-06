class Solution:
    def closestNumber(self, n: int, m: int) -> int:
        self.n = n
        self.m = m

        lower_multiple, upper_multiple = self.upperlowermultiple()

        return self.distance_from_n(lower_multiple, upper_multiple)

    def upperlowermultiple(self):
        floor_value = self.n // self.m

        lower_multiple = floor_value * self.m
        upper_multiple = (floor_value + 1) * self.m

        return lower_multiple, upper_multiple

    def distance_from_n(self, lower_multiple, upper_multiple):
        lower_distance = abs(self.n - lower_multiple)
        upper_distance = abs(self.n - upper_multiple)

        if lower_distance < upper_distance:
            return lower_multiple

        elif lower_distance == upper_distance:
            if abs(lower_multiple) > abs(upper_multiple):
                return lower_multiple
            else:
                return upper_multiple

        else:
            return upper_multiple
