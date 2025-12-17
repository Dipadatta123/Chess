class Chess:
    def __init__(self):
        self.board = [
            ["r","n","b","q","k","b","n","r"],
            ["p","p","p","p","p","p","p","p"],
            [".",".",".",".",".",".",".","."],
            [".",".",".",".",".",".",".","."],
            [".",".",".",".",".",".",".","."],
            [".",".",".",".",".",".",".","."],
            ["P","P","P","P","P","P","P","P"],
            ["R","N","B","Q","K","B","N","R"]
        ]
        self.turn = "white"

    def print_board(self):
        print("  a b c d e f g h")
        for i in range(8):
            print(8 - i, end=" ")
            for j in range(8):
                print(self.board[i][j], end=" ")
            print()
        print()

    def parse_move(self, move):
        try:
            col = {"a":0,"b":1,"c":2,"d":3,"e":4,"f":5,"g":6,"h":7}
            sr = 8 - int(move[1])
            sc = col[move[0]]
            er = 8 - int(move[3])
            ec = col[move[2]]
            return sr, sc, er, ec
        except:
            return None

    def clear_path(self, sr, sc, er, ec):
        dr = (er - sr)
        dc = (ec - sc)
        step_r = (dr > 0) - (dr < 0)
        step_c = (dc > 0) - (dc < 0)
        r, c = sr + step_r, sc + step_c
        while (r, c) != (er, ec):
            if self.board[r][c] != ".":
                return False
            r += step_r
            c += step_c
        return True

    def is_valid_move(self, sr, sc, er, ec):
        piece = self.board[sr][sc]
        if piece == ".":
            return False

        if self.turn == "white" and piece.islower():
            return False
        if self.turn == "black" and piece.isupper():
            return False

        target = self.board[er][ec]
        if target != "." and piece.isupper() == target.isupper():
            return False

        dr = er - sr
        dc = ec - sc

        if piece.lower() == "p":
            direction = -1 if piece.isupper() else 1
            start = 6 if piece.isupper() else 1
            if dc == 0 and dr == direction and target == ".":
                return True
            if dc == 0 and sr == start and dr == 2 * direction and target == "." and self.board[sr + direction][sc] == ".":
                return True
            if abs(dc) == 1 and dr == direction and target != ".":
                return True
            return False

        if piece.lower() == "r":
            return (sr == er or sc == ec) and self.clear_path(sr, sc, er, ec)

        if piece.lower() == "b":
            return abs(dr) == abs(dc) and self.clear_path(sr, sc, er, ec)

        if piece.lower() == "q":
            return (sr == er or sc == ec or abs(dr) == abs(dc)) and self.clear_path(sr, sc, er, ec)

        if piece.lower() == "n":
            return (abs(dr), abs(dc)) in [(1,2),(2,1)]

        if piece.lower() == "k":
            return abs(dr) <= 1 and abs(dc) <= 1

        return False

    def move(self, move):
        parsed = self.parse_move(move)
        if not parsed:
            return False
        sr, sc, er, ec = parsed
        if not self.is_valid_move(sr, sc, er, ec):
            return False
        self.board[er][ec] = self.board[sr][sc]
        self.board[sr][sc] = "."
        self.turn = "black" if self.turn == "white" else "white"
        return True


def main():
    game = Chess()
    while True:
        game.print_board()
        move = input(f"{game.turn} move (e2e4 or quit): ").lower()
        if move == "quit":
            break
        if not game.move(move):
            print("Invalid move!")


if __name__ == "__main__":
    main()