import ctypes

class MeraList: 
    def __init__(self): 
        self.size = 1       # size that an array can store the maximum items 
        self.n = 0            # it shows how many items are in the array current now

        #Create a C type array with size = self.size 
        self.A = self.__make_array(self.size) 

# to find the lenght of the array 
    def __len__(self): 
        return self.n

    def __str__(self): 
        # [1,2,3]
        result = ''
        for i in range(self.n): 
            result = result + str(self.A[i])+ ','
        return '['+ result[:-1] + ']'

    def __getitem__(self, index ):
        if 0<= index < self.n : 
            return self.A[index]
        else : 
            return   'IndexError- index out of range '
        # pass
    def __delitem__(self, pos):
        # delete
        if 0<=pos < self.n  : 
            for i in range(pos,self.n-1): 
                self.A[i]= self.A[i+ 1 ]
            self.n = self.n - 1     

    def append(self,item): 
        # check if vacant 
        if self.n == self.size : 
            # resize
            self.__resize(self.size*2)
    
        # append 
        self.A[self.n]= item 
        self.n = self.n + 1  

    def pop(self): 
        if self.n == 0 : 
            return 'empty list ' 
        item = self.A[self.n-1]
        self.n= self.n -1
        return item  

    def clear(self): 
        self.n = 0 
        self.size =1 

    def find(self,item): 
        for i in range(self.n): 
            if self.A[i]== item : 
                return i 

            return ' value error - not in list ' 

    def insert(self,pos,item): 
        if self.n == self.size : 
             self.__resize(self.size * 2 )

        for i in range(self.n, pos, -1 )  : 
            self.A[i]= self.A[i-1]
        self.A[pos] = item 
        self.n = self.n + 1  

        # else : 
        #     return ' IndexError'

    def remove(self,item):
        pos = self.find(item)

        if type(pos)== int : 
            # delete 
            self.__delitem__(pos)
        else : 
            return pos    

               

    def __resize(self,new_capacity): 
        # create a new array with new capacity 

        B = self.__make_array(new_capacity)
        self.size = new_capacity
        # copy the content of  A to B 
        for i in range(self.n): 
            B[i] = self.A[i]

        #reassign  A 
        self.A = B     

    def __make_array(self,capacity):
        #creates a C type array(static, referential) with size capacity 
        return (capacity * ctypes.py_object)()

    

    
  
L = MeraList()


L.append('thala')
L.append('hitman')
L.append('king ')
# # print(L)
# L.pop()
# L.pop()
# L.pop()
# print(L.pop())
# print(L)
L.remove('thala')

# L.insert(1,'god sachin') 
# del L[100]
print(L)

# print(L)
