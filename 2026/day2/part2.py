from collections import Counter

color_map: dict[str, int] = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}

with open("./input.txt", "r") as f:
    distance_measure: str = f.read().strip()


def robot_movement(instructions: str) -> tuple[int, int]:
    counts: Counter[str] = Counter(instructions)
    total: int = 0
    current: int = 0  # Starts on 'r'

    for _ in range(len(instructions)):
        best_distance: int = 0
        best_color: str = ""

        for color, pos in color_map.items():
            if counts[color] == 0:
                continue

            step: int = (pos - current) % 6 or 6
            if step > best_distance:
                best_distance = step
                best_color = color

        total += best_distance
        counts[best_color] -= 1
        current = color_map[best_color]

    return (total, current)


total, current = robot_movement(distance_measure)
print(f"Total: {total}, Final pos: {current}")
