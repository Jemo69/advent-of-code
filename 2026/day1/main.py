from collections import Counter

list = []
with open("input.txt", "r") as f:
    text = f.readlines()
    for i in text:
        item = int(i.replace("\\n", " "))
        list.append(item)
    print(list)
top_3 = Counter(list).most_common(3)
print(top_3)
print(type(top_3))
y = 1
for i in top_3:
    x = i[0]
    y = y * x
print(y)
least_3 = Counter(list).most_common()[:-4:-1]
print(least_3)
least_y = 1
for i in least_3:
    least_x = i[0]
    least_y = least_y * least_x
print(least_y)
