#the first problem is to find the sum of n natural numbers 
class Solution: 
    def natural_number_sum(self,n): 
        self.given_n = n 
        sum_ = 0 
        for i in range(1,self.given_n+ 1 ): 
            sum_ = sum_ + i 
        return sum_ 
# the second problem is to find the factorial of the given number 
    def factorial(self,n ): 
        self.n = n 
        factorial_output = 1 
        for j in range(1,self.n+ 1 ): 
            factorial_output = factorial_output * j 
        return factorial_output    

# the third problem is to find the quadratic equation roots of the equation\

    def roots(self,a,b,c): 
        self.a = a 
        self.b = b 
        self.c = c 
        roots = []
        D =( self.b**2 )- (4*self.a*self.c) 
        if D == 0 : 
            x1 =( - self.b)/(2*self.a) 
            roots.append(x1)
            roots.append(x1)
        elif D > 0 : 
            y1 = (-(self.b) + ((D)**0.5 )) /(2* self.a) 
            roots.append(y1)
            y2 =  (-(self.b) - ((D)**0.5 ) )/( 2* self.a)
            roots.append(y2)
        else : 
            return -1 

        return roots    
    def GCD(self,a,b): 
        self.a = a 
        self.b = b 
        divisors_of_a = list()
        divisors_of_b = list()
        common_divisors = list()
        for i in range(1,self.a + 1 ): 
            if self.a % i == 0: 
                divisors_of_a.append(i)
            else : 
                pass 
        for j in range(1,self.b+ 1 ) : 
            if self.b % j == 0: 
                divisors_of_b.append(j)
            else : 
                pass 
        # now check the common divisors in both list then will return the max number 
        for k in divisors_of_a: 
            if k in divisors_of_b: 
                common_divisors.append(k)
            else : 
                return 
        # return common_divisors  
        # now lets see which element is the greatest element in this that will be our greates common divisor for this 
        greates_common_divisor = common_divisors[0]
        for value in common_divisors: 
            # for a in common_divisors : 
            if value > greates_common_divisor: 
                greates_common_divisor =  value 
            else : 
                pass 
        return greates_common_divisor  
    # it is the traditional approach for solving this problem its time complexity is so high so we just avoid this method but there are another method that has low time complexity 
    # but currently i solved this problem using this approach . 
    # now the next problem is sum of natural number cubes 
    # 
    def cube_sum(self,n ): 
        self.n_ = n 
        sum_cube = 0 
        for i in range(1,self.n_+1) : 
            sum_cube = sum_cube + (i**3)
        return sum_cube  

    def median_of_array(self,arr): 
        self.array = arr 
        mid_index = len(self.array)//2
        return_value = 0
        if len(self.array) % 2!=0 : 
            return_value = self.array[mid_index]
        else : 
            return_value = (self.array[(mid_index)]+ self.array[(mid_index-1 )])/2
        return return_value        

    def closest(self,n,m ): 
        self.n = n 
        self.m = m 
        self.lower_multiple, self.upper_multiple = self.lower_upper_multiple()
        # return self.upper_multiple, self.lower_multiple
        # let make a another method for calculating the upper and lower multiple 
        return self.distance_from_n()
    def lower_upper_multiple(self): 
        floor_value = self.n//self.m
        self.lower = floor_value * self.m 
        self.higher = (floor_value + 1) * self.m 
        return self.lower, self.higher  
    # making another method for return the result that is closest to m and divisible by n 
    def distance_from_n(self): 
        lower_distance = abs(self.n- self.lower_multiple)   
        upper_distance = abs(self.n - self.upper_multiple)
        if lower_distance < upper_distance: 
            return self.lower_multiple
        if upper_distance> lower_distance: 
            return self.lower_multiple
        else : 
            if abs(self.lower_multiple)> abs(self.upper_multiple) : 
                return self.lower_multiple
            return self.upper_multiple

    def count_perfect_squares_till_N(self,n): 
        self.n = n 
        self.array_of_perfect_square = []
        for i in range (1,self.n+ 1 ): 
            # we apply the binary search on each iteration for checking that any number is perfect square or not 
            self.low_value = 0 
            self.high_value = i 
            
            while self.high_value >= self.low_value:         # if we do not put equal condition then the loop terminates without checking the last remaining element.
                self.mid_value = (self.high_value + self.low_value)//2
                if self.mid_value* self.mid_value == i :
                    self.array_of_perfect_square.append(self.mid_value) 
                    break  
                    # self.high_value = self.mid_value + 1 
                elif self.mid_value * self.mid_value< i : 
                    self.low_value = self.mid_value + 1
                else : 
                    self.high_value = self.mid_value - 1  
        return len(self.array_of_perfect_square)             


    def mean_of_array(self,arr): 
        self.arr = arr 
        self.total = 0
        total_number_of_elements= len(self.arr) 
        for i in self.arr: 
            self.total = self.total + i 
        self.average = (self.total)// (total_number_of_elements)
        return self.average

    def check_for_powers(self, x, y):
        
        if x == 1:
            if y == 1:
                return True
            else:
                return False

        power = 1

        while power <= y:

            if power == y:
                return True

            power = power * x

        return False
        



    
    
m = Solution()
print(m.check_for_powers(2,8)) 