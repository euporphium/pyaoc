def solve(data: list[str]) -> int:
    """
    Count squares at any rotation whose four corners are all trees.

    Takes each pair of trees as the edge A -> B, rotates that edge 90
    degrees to find the other two corners, and checks both are trees:

        a  b
        d  c

    B is always strictly right of A and on the same row or lower, so
    each square is found from exactly one of its four edges.
    """

    trees = [
        (i, j) for i, row in enumerate(data) for j, col in enumerate(row) if col == "#"
    ]
    tree_set = set(trees)

    squares = 0

    for n, (a_i, a_j) in enumerate(trees):
        for b_i, b_j in trees[n + 1 :]:
            edge_j = b_j - a_j
            if edge_j <= 0:
                continue
            edge_i = b_i - a_i

            c = (b_i + edge_j, b_j - edge_i)
            d = (a_i + edge_j, a_j - edge_i)

            if c in tree_set and d in tree_set:
                squares += 1

    return squares
