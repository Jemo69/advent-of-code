with open("./input.txt", "r") as f:
    area: list[str] = [line.strip() for line in f]

# 1. Put every '#' coordinate (r, c) into a set
trees: set[tuple[int, int]] = set()
for r, row in enumerate(area):
    for c, char in enumerate(row):
        if char == "#":
            trees.add((r, c))

count: int = 0

# 2. Try every pair of trees as one side of a square
for r1, c1 in trees:
    for r2, c2 in trees:
        if (r1, c1) == (r2, c2):
            continue  # Skip comparing a tree to itself

        # How far we moved from tree 1 to tree 2
        dr: int = r2 - r1
        dc: int = c2 - c1

        # 3. Turn 90 degrees (swap dr/dc, flip one sign) to find the other 2 corners
        corner3: tuple[int, int] = (r2 + dc, c2 - dr)
        corner4: tuple[int, int] = (r1 + dc, c1 - dr)

        if corner3 in trees and corner4 in trees:
            count += 1

# Every square has 4 sides, so we counted each one 4 times
print(count // 4)
