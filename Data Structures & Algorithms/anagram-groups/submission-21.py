class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        mapper={}
        result=[]
        for word in strs:
            counter=[0]*26
            for char in word:
                counter[ord(char)-ord('a')]+=1
            if tuple(counter) not in mapper:
                mapper[tuple(counter)]=mapper.get(tuple(counter),[word])
            else:
                mapper[tuple(counter)].append(word)
        for value in mapper.values():
            result.append(value)
        return result