import time
from collections.abc import Callable
from typing import Any

from minimax import MinimaxPlayer
from players import RandomPlayer, TacticalPlayer
from tictactoe import TicTacToeState
from main import play_game


def evaluate_matchup(
    game_factory: Callable[[], Any],
    minimax_depth: int,
    opponent_factory: Callable[[int], Any],
    num_games: int = 100,
) -> tuple[int, int, int, float]:
    wins, draws, losses = 0, 0, 0
    half = num_games // 2
    start_time = time.perf_counter()
    for i in range(half):
        res = play_game(
            game_factory(),
            MinimaxPlayer(depth=minimax_depth, seed=i),
            opponent_factory(i),
        )
        if res == "MAX":
            wins += 1
        elif res == "DRAW":
            draws += 1
        else:
            losses += 1
    for i in range(half):
        res = play_game(
            game_factory(),
            opponent_factory(i + half),
            MinimaxPlayer(depth=minimax_depth, seed=i + half),
        )
        if res == "MIN":
            wins += 1
        elif res == "DRAW":
            draws += 1
        else:
            losses += 1
    avg_ms = ((time.perf_counter() - start_time) / num_games) * 1000
    return wins, draws, losses, avg_ms


def run_experiments() -> None:
    depths = [1, 2, 3, 4, 5]
    opponents: dict[str, Callable[[int], Any]] = {
        "RandomPlayer": lambda seed: RandomPlayer(seed=seed),
        "TacticalPlayer": lambda seed: TacticalPlayer(seed=seed),
        "Minimax(d=9) [optimal]": lambda seed: MinimaxPlayer(depth=9, seed=seed),
    }

    for opp_name, opp_factory in opponents.items():
        print(f"\n=== Minimax vs {opp_name} (100 games: 50 as MAX + 50 as MIN) ===")
        print(
            f"{'Depth':<7} | {'Wins':<6} | {'Draws':<6} | {'Losses':<6} | {'Avg time [ms]':<13}"
        )
        print("-" * 50)
        for d in depths:
            wins, draws, losses, avg_ms = evaluate_matchup(
                game_factory=TicTacToeState,
                minimax_depth=d,
                opponent_factory=opp_factory,
                num_games=100,
            )
            print(f"{d:<7} | {wins:<6} | {draws:<6} | {losses:<6} | {avg_ms:<13.2f}")


if __name__ == "__main__":
    run_experiments()
