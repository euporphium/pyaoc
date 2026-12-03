def solve(data: list[str]) -> int:
    """
    Return the maximum travel distance by grouping visits in reverse color order.
    """

    program = data[0]
    reverse_order = "rvbgyo"
    farthest = max((reverse_order.index(color) for color in program), default=0)
    return len(program) * len(reverse_order) - farthest