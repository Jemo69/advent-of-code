def main() -> None:
    moves: list[str] = []
    with open("./input.txt") as f:
        for line in f:
            moves.append(line.strip())

    starting_point: int = 50
    zero_hits: int = 0
    end_positions: list[int] = []

    for move in moves:
        direction: str = move[0]
        steps: int = int(move[1:])

        if direction == "R":
            # Every multiple of 100 crossed or landed on is a zero hit
            quotient, starting_point = divmod(starting_point + steps, 100)
            zero_hits += quotient

        elif direction == "L":
            prev_point: int = starting_point
            quotient, starting_point = divmod(starting_point - steps, 100)
            # abs(quotient) counts full backward wraps past 0
            crossings: int = abs(quotient)

            # Stepping off 0 (e.g. 0 -> -5) gives quotient -1 without hitting 0 again
            if prev_point == 0 and crossings > 0:
                crossings -= 1
            # Landing directly on 0 (e.g. 99 -> 0) gives quotient 0, so add 1 for the landing
            if starting_point == 0:
                crossings += 1

            zero_hits += crossings

        end_positions.append(starting_point)

    print(f"Landed on 0 (Part 1): {end_positions.count(0)}")
    print(f"Passed or landed on 0 (Part 2): {zero_hits}")
    print(f"End positions: {end_positions}")


if __name__ == "__main__":
    main()
