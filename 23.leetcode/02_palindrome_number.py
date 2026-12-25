# Given an integer x, return true if x is a palindrome, and false otherwise.
class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x>=0:
            a=str(x)
            sum=""
            for j in range(len(a)-1,-1,-1):
                    sum=sum+a[j]
            if sum==a:
                return bool(1)
        return bool(0)