class Solution(object):
    def floodFill(self, image, sr, sc, color):
        old = image[sr][sc]
        if old == color:
            return image
            
        row, col = len(image), len(image[0])
        
        def dfs(r, c):
            if r < 0 or c < 0 or r >= row or c >= col or image[r][c] != old:
                return
            image[r][c] = color
            dfs(r - 1, c)
            dfs(r, c - 1)
            dfs(r + 1, c)
            dfs(r, c + 1)
            
        dfs(sr, sc)
        return image
