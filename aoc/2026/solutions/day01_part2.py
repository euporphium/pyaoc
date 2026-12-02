import heapq
import math
from collections import Counter


def solve(crates: list[str]) -> int:
    """
    Count how often each crate ID appears in the list.
    Return the product of the three least common IDs.
    """

    counts = Counter(crates)
    n_least_common = heapq.nsmallest(3, counts.items(), key=lambda item: item[1])

    return math.prod(int(crate) for crate, _ in n_least_common)
