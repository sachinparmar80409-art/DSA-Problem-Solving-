
# problem : Some people are standing in a queue at positions 1 to n. In each round, people at even positions are selected to form a new queue. The same process is repeated on the new queue until only one person remains. Find the original position of the person who remains.
# class Solution:
#     def nthPosition(self, n: int) -> int:
#         self.n = n 
#         # self.new_queue_values = new_queue
#         self.results()
#         return self.last_person()
#     def results(self): 
#         new_queue = list()
#         self.new_queue_values = new_queue
#         for i in range(1,self.n+1) : 
#             if i%2 ==0 : 
#                 new_queue.append(i)
#             else : 
#                 pass    
#         # print(new_queue)

#     def last_person(self):
#         while len(self.new_queue_values)>1 : 
#             temp = list()
#             for index , value in enumerate(self.new_queue_values, start = 1 ): 
#                 if index%2 == 0 : 
#                     temp.append(value)
#                 else : 
#                     pass 

#             self.new_queue_values = temp

#         print(self.new_queue_values)


# s = Solution()
# s.nthPosition(100)                   


# I first tried solving this problem using my own logic, and it worked fine when I tested it in VS Code. But when I submitted it on GeeksforGeeks, it didn't get accepted. Let's see what other approaches we can use to solve it.


#After struggling with this problem, I discussed it with ChatGPT and understood the pattern behind it: the answer is always the greatest power of 2 less than or equal to n.

# With this understanding, I implemented the optimized approach, and GeeksforGeeks accepted my solution!

# Today, I learned how identifying patterns can help us come up with better and more efficient solutions. ChatGPT helped me understand this approach along the way.





class Solution:
    def nthPosition(self, n: int) -> int:
        power = 1

        while power * 2 <= n:
            power = power * 2

        return power

# obj = Solution()
# print(obj.nthPosition(100))    

      

