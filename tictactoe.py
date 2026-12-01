from typing import Self

MAX_SYMBOL = "O"
MIN_SYMBOL = "X"
EMPTY = " "

WINNING_LINES = (
    (0, 1, 2),
    (3, 4, 5),
    (6, 7, 8),
    (0, 3, 6),
    (1, 4, 7),
    (2, 5, 8),
    (0, 4, 8),
    (2, 4, 6),
)

WEIGHTS = (3, 2, 3, 2, 4, 2, 3, 2, 3)


class TicTacToeState:
    def __init__(
        self,
        board: list[str] | None = None,
        max_turn: bool = True,
    ) -> None:
        if board is None:
            self.board = [EMPTY] * 9
        else:
            self.board = list(board)
        self.max_turn = max_turn

    def is_max_turn(self) -> bool:
        return self.max_turn

    def get_winner(self) -> str | None:
        for a, b, c in WINNING_LINES:
            if (
                self.board[a] != EMPTY
                and self.board[a] == self.board[b] == self.board[c]
            ):
                return self.board[a]
        return None

    def is_terminal(self) -> bool:
        return self.get_winner() is not None or EMPTY not in self.board

    def get_possible_moves(self) -> list[int]:
        if self.is_terminal():
            return []
        return [i for i, cell in enumerate(self.board) if cell == EMPTY]

    def make_move(self, move: int) -> Self:
        if self.is_terminal():
            raise ValueError("cant make a move after the game is finished")
        if not (0 <= move < 9) or self.board[move] != EMPTY:
            raise ValueError(f"incorrect move: {move}")
        new_board = self.board.copy()
        symbol = MAX_SYMBOL if self.max_turn else MIN_SYMBOL
        new_board[move] = symbol
        return TicTacToeState(board=new_board, max_turn=not self.max_turn)

    def evaluate(self) -> float:
        winner = self.get_winner()
        if winner == MAX_SYMBOL:
            return 100.0
        elif winner == MIN_SYMBOL:
            return -100.0
        elif EMPTY not in self.board:
            return 0.0
        else:
            score = 0.0
            for cell, weight in zip(self.board, WEIGHTS):
                if cell == MAX_SYMBOL:
                    score += weight
                elif cell == MIN_SYMBOL:
                    score -= weight
            return score

    def __str__(self) -> str:
        rows = []
        for i in range(0, 9, 3):
            row = self.board[i : i + 3]
            rows.append(" " + " | ".join(row) + " ")
        return "\n---+---+---\n".join(rows)


if __name__ == "__main__":
    s = TicTacToeState()
    s = s.make_move(4)
    s = s.make_move(1)
    print(s)
    print("score:", s.evaluate(), "| possible moves:", s.get_possible_moves())
