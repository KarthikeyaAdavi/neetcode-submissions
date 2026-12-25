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
        while idx < len(s):
            wordlen=''
            for i in range(idx,len(s)):
                if s[i]!='#':
                    wordlen+=s[i]
                else:
                    break
    
            word_str=i+1
            word_end=i+1+int(wordlen)
            string.append(s[word_str:word_end])
            idx=(int(wordlen)+1+i)
        return string






            
            

