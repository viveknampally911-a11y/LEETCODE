class Solution(object):
    def isIsomorphic(self, s, t):
        ds = []
        dt = []
        for i, j in zip(s, t):
            ds.append(s.index(i))
            dt.append(t.index(j))
        return ds == dt
