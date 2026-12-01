import random
from typing import Any


class MinimaxPlayer:
    def __init__(self, depth: int, seed: int | None = None) -> None:
        if depth < 1:
            raise ValueError("depth has to be >= 1")
        self.depth = depth
        self.rng = random.Random(seed)

    def choose_move(self, state: Any) -> Any:
        moves = state.get_possible_moves()
        if not moves:
            raise ValueError("no possible moves")
        maximizing = state.is_max_turn()
        best_value = float("-inf") if maximizing else float("inf")
        best_moves: list[Any] = []
        for move in moves:
            child = state.make_move(move)
            value = self._minimax(child, self.depth - 1)

            is_better = value > best_value if maximizing else value < best_value
            if is_better:
                best_value = value
                best_moves = [move]
            elif value == best_value:
                best_moves.append(move)

        return self.rng.choice(best_moves)

    def _minimax(self, state: Any, depth: int) -> float:
        if state.is_terminal() or depth == 0:
            return state.evaluate()
        elif state.is_max_turn():
            best_value = float("-inf")
            for move in state.get_possible_moves():
                child = state.make_move(move)
                value = self._minimax(child, depth - 1)
                best_value = max(best_value, value)
            return best_value
        else:
            best_value = float("inf")
            for move in state.get_possible_moves():
                child = state.make_move(move)
                value = self._minimax(child, depth - 1)
                best_value = min(best_value, value)
            return best_value
