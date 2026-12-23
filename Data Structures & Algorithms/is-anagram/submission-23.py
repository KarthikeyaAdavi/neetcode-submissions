class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        counts=[0]*26
        countt=[0]*26
        length=len(s)
        for i in range(length):
            counts[ord(s[i])-ord('a')]+=1
            countt[ord(t[i])-ord('a')]+=1
        if counts==countt:
            return True
        else:
            return False