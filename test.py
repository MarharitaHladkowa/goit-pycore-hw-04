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
