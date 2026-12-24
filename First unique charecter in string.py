class Solution:
    def firstUniqChar(self, s: str) -> int:
        dic={}
        for i in s:
            if i not in dic:
                dic[i]=0
            dic[i]+=1
        for index,i in enumerate(s):
            if dic[i]==1:
                return index
        return -1

        
