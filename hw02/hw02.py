# Друге завдання

import sys


def get_cats_info(path):
    cats_info = []
    try:
        with open(path, "r", encoding="utf-8") as file:
            for line in file:
                parts = line.strip().split(",")
                id, name, age = parts
                cats_info.append({"id": id, "name": name, "age":age})
        return cats_info
    except (FileNotFoundError, ValueError) as error:
        print(f"Ошибка: {error}")
        return []
cats_info = get_cats_info("cats.txt")

print(cats_info)
print(sys.modules.keys())