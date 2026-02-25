import sqlite3

def show_all():
    print("ВЫВОД ВСЕГО")
    connection = sqlite3.connect("users_films.db")
    cursor = connection.cursor()

    cursor.execute("SELECT * from users")
    films = cursor.fetchall()

    connection.close()
    print(films)
    return films


def insert_film(name):
    print("ВСТАВКА ФИЛЬМА - ", name)
    connection = sqlite3.connect("users_films.db")
    cursor = connection.cursor()

    cursor.execute("SELECT MAX(id) FROM users")
    max_id = cursor.fetchone()[0]
    print(max_id)

    #написать запрос на вставку
    query = "INSERT INTO users(id, films) values (?, ?)"
    argv = (max_id + 1, name)
    cursor.execute(query, argv)

    connection.commit()
    connection.close()


if __name__ == '__main__':
    insert_film(name="Бэтмен4")
    show_all()

