import psycopg2
import csv

# Данные для подключения
conn_params = {
    "host": "sql_db",
    "port": 5432,
    "dbname": "analysis",
    "user": "simple",
    "password": "SkyPro_12"
}

# Подключение
conn = psycopg2.connect(**conn_params)
cur = conn.cursor()

# Схема
cur.execute("CREATE SCHEMA IF NOT EXISTS itresume18756;")
cur.execute("SET search_path TO itresume18756;")

# Удаляем таблицы, если есть (для чистоты)
cur.execute("DROP TABLE IF EXISTS orders;")
cur.execute("DROP TABLE IF EXISTS customers;")
cur.execute("DROP TABLE IF EXISTS employees;")

# Создание таблиц
cur.execute("""
    CREATE TABLE customers (
        customer_id VARCHAR(5) PRIMARY KEY,
        company_name VARCHAR(100) NOT NULL,
        contact_name VARCHAR(100) NOT NULL
    );
""")

cur.execute("""
    CREATE TABLE employees (
        employee_id INTEGER PRIMARY KEY,
        first_name VARCHAR(25) NOT NULL,
        last_name VARCHAR(35) NOT NULL,
        title VARCHAR(100) NOT NULL,
        birth_date DATE NOT NULL,
        notes TEXT
    );
""")

cur.execute("""
    CREATE TABLE orders (
        order_id INTEGER PRIMARY KEY,
        customer_id VARCHAR(5) REFERENCES customers(customer_id),
        employee_id INTEGER REFERENCES employees(employee_id),
        order_date DATE NOT NULL,
        ship_city VARCHAR(100) NOT NULL
    );
""")

# Чтение CSV (данные уже загружены в переменные тренажёра)
# Но для локальной проверки можно прочитать файлы:
# with open('customers_data.csv', newline='') as f:
#     customers_data = [row for row in csv.reader(f) if 'customer_id' not in row]

# Вставка данных
for row in customers_data:
    cur.execute("""
        INSERT INTO customers (customer_id, company_name, contact_name)
        VALUES (%s, %s, %s)
        RETURNING customer_id;
    """, (row[0], row[1], row[2]))
    conn.commit()
    res_customers = cur.fetchall()

# Аналогично для employees и orders...

# Закрытие соединения
cur.close()
conn.close()