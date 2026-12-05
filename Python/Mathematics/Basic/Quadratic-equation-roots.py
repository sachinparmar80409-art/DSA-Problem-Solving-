import math 
class Solution:
    def quadraticRoots(self, a, b, c):
        self.a = a 
        self.b = b 
        self.c = c 
        return self.Discriminant_calculate()

    def Discriminant_calculate(self): 
        roots_of_equation = []
        D = (self.b)**2 - (4*self.a*self.c) 
        if D > 0 : 
            x1 = ( -self.b + D**0.5 )/(2*self.a) 
            x1= math.floor(x1)
            roots_of_equation.append(x1)
            x2 = (-self.b - D**0.5)/(2*self.a)
            x2 = math.floor(x2)
            roots_of_equation.append(x2)
        elif D==0 : 
            y1 = y2 = (-self.b)/(2*self.a)
            roots_of_equation.append(y1)
            roots_of_equation.append(y2)

        elif D < 0:
            return [-1] 

        roots_of_equation.sort(reverse=True)
        return roots_of_equation        
