import heapq
import math
from collections import Counter


def solve(crates: list[str]) -> int:
    """
    Count how often each crate ID appears in the list.
    Return the product of the three most common IDs.
    """

    counts = Counter(crates)
    n_most_common = counts.most_common(3)

    return math.prod(int(crate) for crate, _ in n_most_common)
