import sqlite3

# Создаем соединение с базой данных (файл создастся автоматически)
conn = sqlite3.connect('users_films.db')
cursor = conn.cursor()

# Создаем таблицу users
cursor.execute('''
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    films TEXT NOT NULL
)
''')

# Добавляем две записи с фильмами
cursor.execute("INSERT INTO users (films) VALUES ('Интерстеллар')")
cursor.execute("INSERT INTO users (films) VALUES ('Крестный отец')")

# Сохраняем изменения
conn.commit()

# Проверяем, что данные добавились
cursor.execute("SELECT * FROM users")
rows = cursor.fetchall()

print("Таблица users создана и наполнена данными:")
print("ID | Films")
print("-" * 50)
for row in rows:
    print(f"{row[0]} | {row[1]}")

# Закрываем соединение
conn.close()

print("\nБаза данных 'users_films.db' успешно создана!")
