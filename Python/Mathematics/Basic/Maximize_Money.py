# Problem: Given n houses arranged in a row, each containing k amount of money, find the maximum money that can be robbed without robbing two adjacent houses.


class Solution:
    def maximizeMoney(self,n,k):
        self.n = n 
        self.n_for_counting_house = n
        self.k = k 
        self.robbedMoney()
        # return self.n_for_counting_house
        return self.return_maximumMoney()


    def robbedMoney(self): 
        if self.n % 2 != 0 : 
            self.n_for_counting_house = self.n_for_counting_house + 1 

    def return_maximumMoney(self): 
        self.max_money = (self.n_for_counting_house//2) * self.k
        return self.max_money





