class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for horizontal_row in board:
            horizontal_numbers_only =  [x for x in horizontal_row if x != "."]

            if len(horizontal_numbers_only) != len(set(horizontal_numbers_only)):
                return False

        verticals= list(zip(board[0], board[1], board[2], board[3], board[4], board[5], board[6], board[7], board[8]))
        for vertical_row in verticals:
            row_numbers_only =  [x for x in vertical_row if x != "."]

            if len(row_numbers_only) != len(set(row_numbers_only)):
                return False

        for i in range(0, 9, 3):
            for j in range(0, 9, 3):
                small_box_zip = list(zip(board[i], board[i + 1], board[i + 2]))[j:j + 3]
                small_box_zip = [num for row in small_box_zip for num in row if num != "."]

                if len(small_box_zip) != len(set(small_box_zip)):
                        return False
        
        return True
        
        