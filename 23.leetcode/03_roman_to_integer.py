# Roman numerals are represented by seven different symbols: I, V, X, L, C, D and M.
class Solution:
    def romanToInt(self, s: str) -> int:
        count=0
        sum=0
        for i in s:
            if i=="I":
                i=1
            if i=="V":
                i=5
            if i=="X":
                i=10
            if i=="L":
                i=50
            if i=="C":
                i=100
            if i=="D":
                i=500
            if i=="M":
                i=1000
            sum=sum+i
        return(sum)