arr = [0,2, 5, 8,8,8, 12, 16, 23, 38, 56]
k = 23
first_occurrence = 8 # have to find out the first occurrence of  8 on which index 
n = 36 # number for checking the perfect square
# searching particular element 

class Solution : 
    def searching_element(self,arr,k ): 
        self.arr = arr 
        self.k = k 
        return self.result()
    def result(self): 
        self.low_index =  0 
        self.high_index = len(self.arr)- 1 
        while self.low_index<=self.high_index: 
            self.mid_index = (self.low_index+ self.high_index)//2
            if self.arr[self.mid_index] == self.k : 
                return f'given numeber is on index :{self.mid_index}'
            elif self.arr[self.mid_index]> self.k : 
                self.high_index = self.mid_index - 1 
            else : 
                self.low_index = self.mid_index + 1 
        return ' particular element nahi he re baba isme '

    # adding a new method for finding the first occurrence of the element 
    def first_occurrence(self,arr,first):           # we will call this method directly with help of object 
        self.array1 = arr 
        self.first_occurrence_element = first 

        self.low_index1 = 0 
        self.high_index2 = len(self.array1)- 1
        self.first_occurrence_element_index = 'he hi nahi re baba isme' 
        while self.high_index2>=self.low_index1: 
            self.mid_index2 = (self.low_index1+self.high_index2) //2
            if self.array1[self.mid_index2]== self.first_occurrence_element : 
                self.first_occurrence_element_index = self.mid_index2 
                self.high_index2 = self.mid_index2 - 1 
            elif self.array1[self.mid_index2]  > self.first_occurrence_element : 
                self.high_index2 = self.mid_index2 -1 
            else : 
                self.low_index1 = self.mid_index2 + 1 

        return f'first occurrence of the element is on index number : {self.first_occurrence_element_index}'  

        # adding another method for finding the last occurrence of the element 
    def last_occurrence(self,arr,first):           # we will call this method directly with help of object 
            self.array1 = arr 
            self.first_occurrence_element = first 
    
            self.low_index2 = 0 
            self.high_index2 = len(self.array1)- 1 
            self.last_occurrence_element_index = 'he hi nahi re baba isme'
            while self.high_index2>=self.low_index2: 
                self.mid_index2 = (self.low_index2+self.high_index2) //2
                if self.array1[self.mid_index2]== self.first_occurrence_element : 
                    self.last_occurrence_element_index = self.mid_index2 
                    self.low_index2 = self.mid_index2 + 1  
                elif self.array1[self.mid_index2]  > self.first_occurrence_element : 
                    self.high_index2 = self.mid_index2 -1 
                else : 
                    self.low_index2 = self.mid_index2 + 1 
    
            return f'last occurrence of the element is on index number : {self.last_occurrence_element_index}'


    # adding a another method for checking the given number is    perfect square or not 
    def perfect_square(self,n)  :
        self.n = n 

        self.low_index3 = 0 
        self.high_index3 = self.n 
        while self.high_index3>= self.low_index3: 
            self.calculate_mid = (self.low_index3 + self.high_index3)//2
            if self.calculate_mid * self.calculate_mid == self.n : 
                return 'the given number is perfect square buddy '
            elif self.calculate_mid * self.calculate_mid > self.n : 
                self.high_index3 = self.calculate_mid - 1 
            else : 
                self.low_index3 = self.calculate_mid + 1 
        return ' the given number is not perfect buddy '            


 
E = Solution()
print(E.perfect_square(n))        

