def calculate_salary_stats(file_path):
    total = 0
    count = 0

    try:
        # Відкриваємо файл у режимі читання з кодуванням UTF-8
        with open(file_path, "r", encoding="utf-8") as fh:
            for line in fh:
                line = line.strip()
                # Пропускаємо порожні рядки, якщо вони є у файлі
                if not line:
                    continue
                # Розділяємо рядок на ім'я та зарплату, перетворюємо зарплату на число
                _name, salary_text = line.split(",") 
                total += float(salary_text)
                count += 1
    # Захист від помилок: немає файлу
    except FileNotFoundError:
        print("Файл не знайдено")
        return 0, 0
    # Перевірка на некоректний формат даних
    except ValueError:
        print("Некоректний формат даних")
        return 0, 0
    # Перевірка на порожній файл (щоб не ділити на нуль)
    if count == 0:
        print("Файл порожній")
        return 0, 0
    # Розраховуємо середню зарплату
    average = total / count
    return total, average


total, average = calculate_salary_stats("salary.txt")
print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")