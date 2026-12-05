def solve(data: list[str]) -> int:
    """
    Count axis-aligned squares whose four corners are all trees.

    Treats each tree as the top-left corner A, then tries every side
    length that fits and checks the other three corners:

        a  b
        d  c
    """

    rows, cols = len(data), len(data[0])
    squares = 0

    for a_i, row in enumerate(data):
        for a_j, cell in enumerate(row):
            if cell != "#":
                continue

            for size in range(1, min(rows - a_i, cols - a_j)):
                b = row[a_j + size]
                d = data[a_i + size][a_j]
                c = data[a_i + size][a_j + size]

                if b == d == c == "#":
                    squares += 1

    return squares
