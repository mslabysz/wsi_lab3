import random
from typing import Any


class RandomPlayer:
    def __init__(self, seed: int | None = None):
        self.rng = random.Random(seed)

    def choose_move(self, state: Any) -> Any:
        moves = state.get_possible_moves()
        if not moves:
            raise ValueError("no possible moves")
        return self.rng.choice(moves)


class HumanPlayer:
    def choose_move(self, state: Any) -> Any:
        moves = state.get_possible_moves()
        if not moves:
            raise ValueError("no possible moves")
        move_map = {str(move): move for move in moves}
        while True:
            choice = input(f"possible moves {moves}. Your turn: ").strip()
            if choice in move_map:
                return move_map[choice]
            print("incorrect move, try again")


class TacticalPlayer:
    def __init__(self, seed: int | None = None) -> None:
        self.rng = random.Random(seed)

    def choose_move(self, state: Any) -> Any:
        moves = state.get_possible_moves()
        if not moves:
            raise ValueError("no possible moves")

        maximizing = state.is_max_turn()

        for move in moves:
            child = state.make_move(move)
            if child.is_terminal() and self._is_win(child.evaluate(), maximizing):
                return move

        safe_moves: list[Any] = []
        for move in moves:
            child = state.make_move(move)
            is_safe = True
            for opp_move in child.get_possible_moves():
                opp_child = child.make_move(opp_move)
                if opp_child.is_terminal() and self._is_win(
                    opp_child.evaluate(), not maximizing
                ):
                    is_safe = False
                    break
            if is_safe:
                safe_moves.append(move)

        if safe_moves:
            return self.rng.choice(safe_moves)
        return self.rng.choice(moves)

    @staticmethod
    def _is_win(score: float, for_max: bool) -> bool:
        return score > 0 if for_max else score < 0
