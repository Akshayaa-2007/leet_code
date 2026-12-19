class Solution:
    def reverseWords(self, s: str) -> str:
        rev=[]
        sp=s.split()
        for i in range(len(sp)-1,-1,-1):
            rev.append(sp[i])
            if i!=0:
                rev.append(" ")
        return "".join(rev)
