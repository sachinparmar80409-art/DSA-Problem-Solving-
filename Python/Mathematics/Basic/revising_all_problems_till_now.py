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


    



    
    
m = Solution()
print(m.cube_sum(5))         