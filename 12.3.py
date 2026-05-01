ru_en = {}
with open("en-ru.txt", encoding="utf-8") as file:
    for line in file:
        parts = line.strip().split(" - ")
        english = parts[0]
        russian_words = parts[1].split(", ")

        for ru in russian_words:
            if ru in ru_en:
                ru_en[ru].append(english)
            else:
                ru_en[ru] = [english]
russian_words = sorted(ru_en.keys())
with open("ru-en.txt", "w", encoding="utf-8") as file:
    for ru in russian_words:

        en_words = sorted(ru_en[ru])
        file.write(f"{ru} – {', '.join(en_words)}\n")

print("Словарь создан!")
print("\nРусско-английский словарь:")
with open("ru-en.txt", encoding="utf-8") as file:
    print(file.read())