from typing import Any

from minimax import MinimaxPlayer
from players import RandomPlayer, HumanPlayer
from tictactoe import TicTacToeState


def play_game(
    initial_state: Any,
    max_player: Any,
    min_player: Any,
    verbose: bool = False,
) -> str:
    state = initial_state
    while not state.is_terminal():
        if verbose:
            print(f"{state}\n")
        player = max_player if state.is_max_turn() else min_player
        move = player.choose_move(state)
        state = state.make_move(move)
    if verbose:
        print(state)
    score = state.evaluate()
    if score > 0:
        return "MAX"
    elif score < 0:
        return "MIN"
    else:
        return "DRAW"


if __name__ == "__main__":
    result = play_game(
        initial_state=TicTacToeState(),
        max_player=MinimaxPlayer(depth=3, seed=42),
        min_player=HumanPlayer(),
        verbose=True,
    )
    print("winner:", result)
