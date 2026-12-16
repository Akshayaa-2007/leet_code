class Solution:
    def subtractProductAndSum(self, n: int) -> int:
        res=0
        product=1
        sum=0
        while(n>0):
            digit=n%10
            product*=digit
            sum+=digit
            n//=10
        return product-sum
