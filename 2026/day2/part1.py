# color_map = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
color_map = {"r": 6, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
distance_measure = ""
with open("./input.txt", "r") as f:
    new_file = f.read()
    distance_measure = new_file.strip("\n")

list_moves = list(distance_measure)


def robot_movement(total, current=0):
    for i in list_moves:
        if i == "o":
            something = color_map["o"]
            total += (something - current) % 6 or 6
            current = something
        elif i == "b":
            something = color_map["b"]
            total += (something - current) % 6 or 6
            current = something
        elif i == "y":
            something = color_map["y"]
            total += (something - current) % 6 or 6
            current = something
        elif i == "r":
            something = color_map["r"]
            total += (something - current) % 6 or 6
            current = something
        elif i == "v":
            something = color_map["v"]
            total += (something - current) % 6 or 6
            current = something
        elif i == "g":
            something = color_map["g"]
            total += (something - current) % 6 or 6
            current = something

    return (total, current)


total = 0
current = 0
hello = robot_movement(total, current)
print(f"{hello[0], hello[1]}")
