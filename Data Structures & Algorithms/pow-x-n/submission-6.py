class Solution:
    def power(self,base,n):
        if n == 0:
            return 1
        if n % 2 == 0:
            half = self.power(base,n//2)
            return half * half
        else:
            return base * self.power(base,n-1)
        
    def myPow(self, x: float, n: int) -> float:

        if n > 0:
            return self.power(x,n)
        n = -(n)
        return 1/self.power(x,n)
