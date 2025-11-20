from flask import Flask, request, jsonify
import mysql.connector
import time
import socket  # 用于检测DNS解析

app = Flask(__name__)


# 检测mysql_db是否能解析
def check_mysql_host():
    max_retries = 15
    for i in range(max_retries):
        try:
            socket.gethostbyname("mysql_db")  # 解析主机名
            print("mysql_db解析成功")
            return True
        except socket.gaierror:
            print(f"mysql_db解析失败（{i + 1}/{max_retries}），重试中...")
            time.sleep(2)
    raise Exception("mysql_db主机名解析失败，请检查Docker网络")


# 连接MySQL（带重试）
def get_db_conn():
    # 先确保主机名能解析
    check_mysql_host()

    max_retries = 20
    for i in range(max_retries):
        try:
            conn = mysql.connector.connect(
                host="mysql_db",
                user="root",
                password="root123",
                database="mydb",
                connect_timeout=5
            )
            print(f"MySQL连接成功（重试{i}次）")
            return conn
        except mysql.connector.Error as e:
            print(f"MySQL连接失败（{i + 1}/{max_retries}）：{e}")
            time.sleep(2)
    raise Exception("MySQL连接超时")


# 初始化数据库
def init_db():
    conn = get_db_conn()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS items (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(50) NOT NULL,
            price FLOAT NOT NULL
        )
    """)
    conn.commit()
    cursor.close()
    conn.close()


# 测试接口
@app.route("/items", methods=["GET"])
def get_items():
    try:
        conn = get_db_conn()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM items")
        items = cursor.fetchall()
        cursor.close()
        conn.close()
        return jsonify(items), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/items", methods=["POST"])
def add_item():
    data = request.json
    if not data or "name" not in data or "price" not in data:
        return jsonify({"error": "参数缺失"}), 400
    try:
        conn = get_db_conn()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO items (name, price) VALUES (%s, %s)",
            (data["name"], data["price"])
        )
        conn.commit()
        cursor.close()
        conn.close()
        return jsonify({"msg": "添加成功"}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000, debug=True)