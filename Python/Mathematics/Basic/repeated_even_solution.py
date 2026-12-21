
# problem : Some people are standing in a queue at positions 1 to n. In each round, people at even positions are selected to form a new queue. The same process is repeated on the new queue until only one person remains. Find the original position of the person who remains.
class Solution:
    def nthPosition(self, n: int) -> int:
        self.n = n 
        # self.new_queue_values = new_queue
        self.results()
        return self.last_person()
    def results(self): 
        new_queue = list()
        self.new_queue_values = new_queue
        for i in range(1,self.n+1) : 
            if i%2 ==0 : 
                new_queue.append(i)
            else : 
                pass    
        # print(new_queue)

    def last_person(self):
        while len(self.new_queue_values)>1 : 
            temp = list()
            for index , value in enumerate(self.new_queue_values, start = 1 ): 
                if index%2 == 0 : 
                    temp.append(value)
                else : 
                    pass 

            self.new_queue_values = temp

        print(self.new_queue_values)


s = Solution()
s.nthPosition(100)                   

            







# c = Solution()
# c.nthPosition(10)        

