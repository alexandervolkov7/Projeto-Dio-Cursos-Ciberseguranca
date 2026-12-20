import sqlite3


def fazer_login(user, password):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    query = "SELECT * FROM users WHERE username = ? AND password = ?"
    cursor.execute(query, (user, password))
    result = cursor.fetchone()

    conn.close()

    if result:
        return "acesso permitido."
    else:
        return "acesso negado."
