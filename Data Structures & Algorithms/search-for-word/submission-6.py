class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        # go through every letter
        # backtrack exits if out of bounds or not matching the current i of the word
        # if the i is found mark the spot as seen and search outwards
        # if i == len(word) we've found the word

        # pair (r, c)
        seen = set()
        ROWS, COLS = len(board), len(board[0])

        def search(r, c, i):
            # if we've reached the end
            if i == len(word):
                return True
            # if out of bounds or we've been there
            if not (0 <= r < ROWS) or not (0 <= c < COLS) or (r, c) in seen:
                return False
            
            # if not the right letter
            if board[r][c] != word[i]:
                return False
            
            seen.add((r, c))
            if search(r + 1, c, i + 1) or search(r - 1, c, i + 1) or search(r, c + 1, i + 1) or search(r, c - 1, i + 1):
                return True
            
            seen.remove((r, c))
            return False
        
        for r in range(ROWS):
            for c in range(COLS):
                if search(r, c, 0):
                    return True
        
        return False