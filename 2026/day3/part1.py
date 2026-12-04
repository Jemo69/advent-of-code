area = []
with open("./input.txt", "r") as f:
    area = [list(line.strip()) for line in f]
count = 0
for r in range(0, len(area) - 1):
    for c in range(0, len(area[r])):
        if area[r][c] != "#":
            continue
        max_d = min(len(area) - 1 - r, len(area[r]) - 1 - c)
        for d in range(1, max_d + 1):
            if (
                area[r][c + d] == "#"
                and area[r + d][c] == "#"
                and area[r + d][c + d] == "#"
            ):
                count += 1
print(count)
