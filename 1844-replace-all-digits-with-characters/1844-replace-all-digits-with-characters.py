class Solution:
    def replaceDigits(self, s: str) -> str:
        chars=list(s)
        for i in range(1,len(s),2):
            st=chars[i-1]
            ss=int(chars[i])
            chars[i]=chr(ord(st) + ss)
        return "".join(chars)        