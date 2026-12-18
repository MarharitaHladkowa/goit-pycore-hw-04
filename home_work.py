  #Перше завдання 

def calculate_salary_stats(file_path):
    total = 0.0
    count = 0

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            for line in file:
                parts = line.split(",")
                total += float(parts[1])
                count += 1
        average = total / count
        return (total, average)
    except (FileNotFoundError, ValueError, ZeroDivisionError) as error:
        print(f"Ошибка: {error}")
total, average = calculate_salary_stats("salary_file.txt")
print(f"Загальна сума заробітної плати: {total:g}, Середня заробітна плата: {average:g}")

# Друге завдання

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
def main():
    cats_info = get_cats_info("cats.txt")
    print(cats_info)

if __name__ == "__main__":
    main()


