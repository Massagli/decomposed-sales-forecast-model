import sqlite3


def teste():
    conn = sqlite3.connect("sales_intelligence")

    cursor = conn.cursor()

    # cursor.execute("CREATE TABLE test(title, subject)")
    input = cursor.execute("INSERT INTO test (title, subject) VALUES ('adriel','Massagli')")

    res = cursor.execute("SELECT * FROM test")
    print(res.fetchone())


teste()