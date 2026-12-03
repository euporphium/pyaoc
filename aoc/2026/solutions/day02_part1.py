def solve(data: list[str]) -> int:
    """
    Return the distance traveled by counting laps and adding the final position.
    """

    program = data[0]

    color_positions = {ins: idx for idx, ins in enumerate("roygbv")}

    laps = 0
    curr_pos = 0
    for instruction in program:
        next_pos = color_positions[instruction]

        if next_pos <= curr_pos:
            laps += 1
        curr_pos = next_pos

    return laps * len(color_positions) + curr_pos
