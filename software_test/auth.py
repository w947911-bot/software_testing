# auth.py
from flask import Blueprint, send_file, request, jsonify
import sqlite3  # 用SQLite模拟数据库

auth_bp = Blueprint("auth", __name__)


# 初始化测试数据库（存储用户信息）
def init_db():
    conn = sqlite3.connect("test.db")
    c = conn.cursor()
    # 创建用户表，插入测试用户（用户名：admin，密码：123456）
    c.execute("CREATE TABLE IF NOT EXISTS users (username TEXT, password TEXT)")
    c.execute("INSERT OR IGNORE INTO users VALUES ('admin', '123456')")
    conn.commit()
    conn.close()


init_db()


# 登录页路由（返回页面）
@auth_bp.route("/login")
def login_page():
    return send_file("login.html")


# 登录接口（POST请求，未做SQL注入防护）
@auth_bp.route("/login", methods=["POST"])
def login():
    username = request.json.get("username")
    password = request.json.get("password")

    # 不安全的SQL拼接（存在注入风险）
    conn = sqlite3.connect("test.db")
    c = conn.cursor()
    # 直接拼接用户输入到SQL语句中
    c.execute(f"SELECT * FROM users WHERE username='{username}' AND password='{password}'")
    user = c.fetchone()
    conn.close()

    if user:
        return jsonify({"success": True, "msg": "登录成功"})
    else:
        return jsonify({"success": False, "msg": "用户名或密码错误"}), 400