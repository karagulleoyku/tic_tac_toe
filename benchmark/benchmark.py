import time
import matplotlib.pyplot as plt

from game.state import initial_state, MAX_PLAYER
from ai.minimax import minimax, Stats as MMStats
from ai.alphabeta import alphabeta, Stats as ABStats


def run_benchmark():
    depths = [1, 3, 5, 7, 9]

    mm_time, ab_time = [], []
    mm_nodes, ab_nodes = [], []

    for d in depths:
        # Minimax
        stats = MMStats()
        start = time.perf_counter()
        minimax(initial_state(), d, MAX_PLAYER, stats)
        mm_time.append(time.perf_counter() - start)
        mm_nodes.append(stats.nodes)

        # Alpha-Beta
        stats = ABStats()
        start = time.perf_counter()
        alphabeta(initial_state(), d, -999, 999, MAX_PLAYER, stats)
        ab_time.append(time.perf_counter() - start)
        ab_nodes.append(stats.nodes)

    plot_results(depths, mm_time, ab_time, mm_nodes, ab_nodes)


def plot_results(depths, mm_t, ab_t, mm_n, ab_n):
    plt.figure()
    plt.plot(depths, mm_t, marker="o", label="Minimax")
    plt.plot(depths, ab_t, marker="o", label="Alpha-Beta")
    plt.xlabel("Derinlik")
    plt.ylabel("Süre (s)")
    plt.title("Derinlik – Süre")
    plt.legend()
    plt.grid()

    plt.figure()
    plt.plot(depths, mm_n, marker="o", label="Minimax")
    plt.plot(depths, ab_n, marker="o", label="Alpha-Beta")
    plt.xlabel("Derinlik")
    plt.ylabel("Düğüm Sayısı")
    plt.title("Derinlik – Düğüm Sayısı")
    plt.legend()
    plt.grid()

    plt.show()
