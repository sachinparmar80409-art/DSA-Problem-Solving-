class Solution:
    def cToF(self, c: int) -> float:
        self.c = c 
        return self.converting()
    def converting(self): 
        fehrenheit = ((9/5)*self.c)+ 32 
        return fehrenheit 
        
