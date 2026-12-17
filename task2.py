def get_cats_info(path):
    cats = []

    try:
        with open(path, "r", encoding="utf-8") as fh:
            for line in fh:
                line = line.strip()
                if not line:
                    continue
                cat_id, name, age = line.split(",")
                cat = {"id": cat_id, "name": name, "age": age}
                cats.append(cat)

    except FileNotFoundError:
        print("Файл не знайдено")
        return []
    except ValueError:
        print("Невірний формат даних")
        return []

    return cats


cats_info = get_cats_info("cats.txt")
print(cats_info)
