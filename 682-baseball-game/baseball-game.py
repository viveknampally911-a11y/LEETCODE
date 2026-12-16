class Solution(object):
    def calPoints(self, operations):
        st = []
        for i in operations:
            if i == "C":
                if st:
                    st.pop()
            elif i == "D":
                if st:
                    st.append(st[-1] * 2)
            elif i == "+":
                if len(st) >= 2:
                    st.append(st[-1] + st[-2])
            else:
                st.append(int(i))
        return sum(st)
