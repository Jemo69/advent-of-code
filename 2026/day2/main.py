r = 0
o = 1
y = 2
g = 3
b = 4
v = 5
distance_measure = ""
with open("./test.txt", "r") as f:
    new_file = f.read()
    distance_measure = new_file

list_moves = list(distance_measure)


def robot_mover():
    movement_count = 0
    current_postion = 0
    current = 0
    next = 0
    total_distance = 0
    if movement_count == 0:
        first_red: int = list_moves.index("r")
        current_postion = first_red
        current = r
        movement_count = +1
    for i in range(len(list_moves)):
        index = current_postion + 1
        match list_moves[index]:
            case "o":
                next = o
                step = (next - current) % 6
                current = step
                total_distance += step
            case "b":
                next = b
                step = (next - current) % 6
                current = step
                total_distance += step
            case "r":
                next = r
                step = (next - current) % 6
                current = step
                total_distance += step
            case "y":
                next = y
                step = (next - current) % 6
                current = step
                total_distance += step
            case "v":
                next = v
                step = (next - current) % 6
                current = step
                total_distance += step
    print(total_distance)


robot_mover()
