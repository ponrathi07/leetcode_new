class Solution:
    def defangIPaddr(self, address: str) -> str:
        n="[.]"
        s=""
        for i in address:
            if i==".":
                s+=n
            else:
                s+=i
        return s