#q1
def even_pos(n, pos=1):
    if n==0:
        return 0
    if pos%2== 0:
        return n%10 + even_pos(n//10,pos+1)
    return even_pos(n//10,pos+1)
print(even_pos(583246))
#q2
def reverse_num(n,rev=0):
    if n==0:
        return rev
    rev = rev*10 + n%10
    return reverse_num(n// 10,rev)
print(reverse_num(4827))
#q3
def palindrome(S,i=0):
    if i>=len(S)//2:
        return True
    if S[i]!= S[len(S)-1-i]:
        return False
    return palindrome(S, i + 1)
print(palindrome("level"))
#q4
def count_char(S, ch):
    if S == "":
        return 0
    if S[0] == ch:
        return 1 + count_char(S[1:], ch)
    return count_char(S[1:], ch)
print(count_char("programming", "m"))
#q5
def gcd(a, b):
    if b == 0:
        return a
    return gcd(b, a % b)
print(gcd(48, 18))
#q6
def prime(n, d=2):
    if d == n:
        return True
    if n % d == 0:
        return False
    return prime(n, d + 1)
print(prime(29))
#q7
def remove_char(S, ch):
    if S == "":
        return ""
    if S[0] == ch:
        return remove_char(S[1:], ch)
    return S[0] + remove_char(S[1:], ch)
print(remove_char("mississippi", "s"))
#q8
def binary(n):
    if n == 0:
        return "0"
    if n == 1:
        return "1"
    return binary(n // 2) + str(n % 2)
print(binary(13))
#q9
def digits_only(S):
    if S == "":
        return True
    if S[0] < "0" or S[0] > "9":
        return False
    return digits_only(S[1:])
print(digits_only("50291"))
#q10
def digit_sum(n):
    if n == 0:
        return 0
    return n % 10 + digit_sum(n // 10)
def digital_root(n):
    if n < 10:
        return n
    return digital_root(digit_sum(n))
print(digital_root(9875))