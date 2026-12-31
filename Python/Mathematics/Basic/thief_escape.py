class Solution:
    def totalJumps(self, arr, x, y):
        total = 0

        for height in arr:
            if height <= x:
                total += 1
            else:
                remaining = height - x
                jumps = (remaining + (x - y) - 1) // (x - y)
                total += jumps + 1

        return total