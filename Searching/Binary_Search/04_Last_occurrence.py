arr = [1, 2, 4, 4, 4, 5, 7, 9]
target = 4

class solution :
    def finding_last_occurrence(self,arr,target):
        self.array = arr 
        self.target_element = target 
        return self.results()

    def results(self) : 
        self.low_index = 0 
        self.high_index = len(self.array)-1 
        while self.low_index<=self.high_index: 
            self.mid_value = (self.low_index + self.high_index) //2
            if self.array[self.mid_value] == self.target_element: 
                self.var = self.mid_value
                self.low_index= self.mid_value + 1 
            elif self.array[self.mid_value ]> self.target_element: 
                self.high_index = self.mid_value - 1

            else:
                self.low_index = self.mid_value + 1

        return f'the index is :{self.var}'



obj = solution()
print(obj.finding_last_occurrence(arr,target))



