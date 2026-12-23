# it was a very easy problem we just have to implement the formula and i  round the result to the nearest integer using the round function


class Solution:
    def distance(self, x1: int, y1: int, x2: int, y2: int) -> int:
        self.x1_coordinate = x1 
        self.x2_coordinate = x2 
        self.y1_coordinate = y1 
        self.y2_coordinate = y2 
        return self.result()
    def result(self): 
        distance_formula = ((self.x2_coordinate-self.x1_coordinate)**2 + (self.y2_coordinate-self.y1_coordinate)**2)**0.5
        return round(distance_formula) 

distance = Solution()
print(distance.distance(-20 ,23 ,-15 ,68))

    
        