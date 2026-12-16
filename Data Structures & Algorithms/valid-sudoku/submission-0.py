class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        squares_hash = {}
        columns_hash = {}
        for row_idx, row in enumerate(board):
            row_set = set()
            for col_idx, cell in enumerate(row):
                if cell == ".":
                    continue
                sqr_idx = (row_idx//3, col_idx//3)
                squares_hash[sqr_idx] = squares_hash.get(sqr_idx,set())
                if cell in squares_hash[sqr_idx]:
                    return False
                else:
                    squares_hash.get(sqr_idx).add(cell)
                
                if cell in row_set:
                    return False
                else:
                    row_set.add(cell)

                columns_hash[col_idx] = columns_hash.get(col_idx,set())
                if cell in columns_hash[col_idx]:
                    return False
                else:
                    columns_hash.get(col_idx).add(cell)
        return True