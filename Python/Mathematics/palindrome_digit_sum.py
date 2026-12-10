class Solution:
    def isDigitSumPalindrome(self, n):
        self.n = n 
        self.original_n = n 
        self.original_for_compare = n 
        self.digit_sum()
        self.original_digit_sum = self.digit_sum
        # self.digit_sum()
        return self.reversing_sum_and_comparing()
    def digit_sum(self):
        self.digit_sum = 0 
        while self.n > 0 : 
            last_digit = self.n % 10 

            self.digit_sum = self.digit_sum + last_digit 

            self.n = self.n //10 

        return self.digit_sum   

    def reversing_sum_and_comparing(self): 
        reverse = 0 
        while self.digit_sum > 0 : 
            last_Digit = self.digit_sum % 10 
            reverse = reverse * 10 + last_Digit 
            self.digit_sum = self.digit_sum //10

        if self.original_digit_sum == reverse : 
            return True 
        else : 
            return False     




