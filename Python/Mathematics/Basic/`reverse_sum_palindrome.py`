# Problem: Reverse Sum Palindrome

# Reversing the number and adding it to the original number.
# Checking after each addition if the result is a palindrome.
# Returning -1 if it doesn't become a palindrome within 5 iterations.



class Solution:
    def isSumPalindrome(self, n):

        def is_palindrome(num):
            return str(num) == str(num)[::-1]

        for i in range(6):

            if is_palindrome(n):
                return n

            if i == 5:
                return -1

            reverse_num = int(str(n)[::-1])

            n = n + reverse_num

        return -1
