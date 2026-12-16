class Solution(object):
    def isValid(self, s):
        st=[]
        for i in s:
            if i=="(":
                st.append(")")
            elif i=="[":
                st.append("]")
            elif i=="{":
                st.append("}")
            elif len(st)==0 or i!=st.pop():
                return False
        return len(st)==0
        