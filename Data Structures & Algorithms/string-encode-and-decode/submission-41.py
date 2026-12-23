class Solution:

    def encode(self, strs: List[str]) -> str:
        count=0
        string=''
        for word in strs:
            count=0
            string+=str(len(word))+'#'+word
        return string

    def decode(self, s: str) -> List[str]:
        string=[]
        idx=0
        while idx<len(s):
            word_len=''
            for i in range(idx,len(s)):
                if s[i] !='#':
                    word_len+=s[i]
                else:
                    break
            word_len=int(word_len)
            word_start=i+1
            word_end=word_start+word_len
            string.append(s[word_start:word_end])
            idx=word_end
        return string







            
            

