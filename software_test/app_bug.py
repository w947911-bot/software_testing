from flask import Flask, render_template_string, request, jsonify, session, redirect, url_for

app = Flask(__name__)
app.secret_key = "test_secret_key_123"  # 必须设置secret_key用于session

# 模拟用户数据库
USER_DB = {"admin": "123456"}

# 登录页面HTML（移除input的required属性）
LOGIN_HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>登录页面</title>
    <style>
        .login-box { width: 300px; margin: 50px auto; padding: 20px; border: 1px solid #ccc; }
        .form-item { margin: 10px 0; }
        label { display: inline-block; width: 60px; }
        #error-msg { color: red; display: none; }
    </style>
</head>
<body>
    <div class="login-box">
        <h2>系统登录</h2>
        <div id="error-msg"></div>
        <form id="login-form">
            <div class="form-item">
                <label>用户名：</label>
                <input type="text" id="username" name="username">  <!-- 移除required -->
            </div>
            <div class="form-item">
                <label>密码：</label>
                <input type="password" id="password" name="password">  <!-- 移除required -->
            </div>
            <button type="submit">登录</button>
        </form>
    </div>
    <script>
        document.getElementById("login-form").addEventListener("submit", async (e) => {
            e.preventDefault();
            const username = document.getElementById("username").value.trim();  // 去除首尾空格
            const password = document.getElementById("password").value.trim();
            const errorMsg = document.getElementById("error-msg");

            // 前端清空错误提示
            errorMsg.style.display = "none";

            try {
                const res = await fetch("/login", {
                    method: "POST",
                    headers: { "Content-Type": "application/json" },
                    body: JSON.stringify({ username, password })
                });
                const data = await res.json();
                if (data.success) {
                    window.location.href = data.redirect;  // 跳转到首页
                } else {
                    errorMsg.textContent = data.msg;
                    errorMsg.style.display = "block";
                }
            } catch (err) {
                console.error("请求错误：", err);
                errorMsg.textContent = "网络异常，请重试";
                errorMsg.style.display = "block";
            }
        });
    </script>
</body>
</html>
"""

# 首页HTML
HOME_HTML = """
<h1>欢迎登录系统！</h1>
<p>登录用户：{{ username }}</p>
<a href="/logout">退出登录</a>
"""

# 退出登录页面
LOGOUT_HTML = """
<h1>已退出登录</h1>
<a href="/">返回登录页</a>
"""


# 根路径：登录页
@app.route("/")
def index():
    return render_template_string(LOGIN_HTML)


# 登录接口（引入缺陷：注释密码长度校验）
@app.route("/login", methods=["POST"])
def login():
    username = request.json.get("username", "").strip()
    password = request.json.get("password", "").strip()

    if not username:
        return jsonify({"success": False, "msg": "用户名不能为空"})
    if not password:
        return jsonify({"success": False, "msg": "密码不能为空"})
    # 故意注释密码长度校验（缺陷点：密码长度<6位仍可登录）
    # if len(password) < 6:
    #     return jsonify({"success": False, "msg": "密码长度不能小于6位"})
    if username not in USER_DB:
        return jsonify({"success": False, "msg": "用户名或密码错误"})
    if USER_DB[username] != password:
        return jsonify({"success": False, "msg": "用户名或密码错误"})

    # 保存用户名到session
    session["username"] = username
    return jsonify({"success": True, "redirect": url_for("home")})


# 首页
@app.route("/home")
def home():
    username = session.get("username", "未知用户")
    return render_template_string(HOME_HTML, username=username)


# 退出登录
@app.route("/logout")
def logout():
    session.pop("username", None)
    return render_template_string(LOGOUT_HTML)


if __name__ == "__main__":
    app.run(debug=True)