
class Solution:
    def isPalindrome(self, s: str) -> bool:

        string=s.lower()
        palindrome=''
        length_str=len(string)
        for i in range(length_str):
            if string[i]!=' ' and ('a'<=string[i]<='z' or '0'<=string[i]<='9'):
                palindrome+=(string[i])
        lft=0
        rgt=-1
        n=len(palindrome)
        for i in range(0,n):
            if palindrome[lft]==palindrome[rgt]:
                lft+=1
                rgt-=1
            else:
                return False
            if lft==rgt:
                break
        return True
                