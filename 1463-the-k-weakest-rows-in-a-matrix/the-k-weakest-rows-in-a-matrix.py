class Solution(object):
    def kWeakestRows(self, mat, k):
        res = {}
        
        for i in range(len(mat)):
            c = 0
            for j in range(len(mat[0])):
                if mat[i][j] == 1:
                    c += 1
            res[i] = c
            
        op = sorted(res.items(), key=lambda x: (x[1], x[0]))
        
        os = []
        for row_idx, count in op:
            if len(os) < k:
                os.append(row_idx)
            else:
                break
                
        return os
