def get_cats_info(path):
    cats = [] # Cписок накопичує котів; створюємо до циклу, щоб він не обнулявся

    try:
        # Відкриваємо файл у режимі читання з кодуванням UTF-8
        with open(path, "r", encoding="utf-8") as fh:
            for line in fh:
                line = line.strip() 
                # Пропускаємо порожні рядки, якщо вони є у файлі
                if not line:
                    continue
                # Розділяємо рядок на id, ім'я та вік кота
                cat_id, name, age = line.split(",") 
                cat = {"id": cat_id, "name": name, "age": age}
                cats.append(cat)
    # Захист від помилок: немає файлу 
    except FileNotFoundError:
        print("Файл не знайдено")
        return []
    # Перевірка на некоректні дані
    except ValueError:
        print("Невірний формат даних")
        return []

    return cats


cats_info = get_cats_info("cats.txt")
print(cats_info)