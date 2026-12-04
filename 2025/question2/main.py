def valid_checker(string):
    mid = int(len(string) / 2)
    if len(string) % 2 != 0:
        return False
    else:
        if string[:mid] == string[mid:]:
            return True


def find_repeating_unit(num: int | str):
    s: str = str(num)
    if len(s) < 2:
        return None
    doubled: str = (s + s)[1:-1]
    idx: int = doubled.find(s)
    if idx == -1:
        return None
    # idx + 1 is the length of the smallest repeating block
    return True


def main():
    list_value: list[str] = []
    with open("./input.txt") as file:
        new_file = file.readlines()
        for element in new_file:
            element_new = element.strip("\n")
            for i in element_new.split(","):
                list_value.append(i)

    inviald_sum = 0
    for i in list_value:
        temp_list = i.split("-")
        if temp_list == [""]:
            continue
        for j in range(int(temp_list[0]), int(temp_list[1]) + 1):
            if valid_checker(str(j)):
                print(inviald_sum)
                inviald_sum += j
                print(inviald_sum)
            elif find_repeating_unit(j):
                print(inviald_sum)
                inviald_sum += j
                print(inviald_sum)
        print(f"final andwer : {inviald_sum}")


main()
