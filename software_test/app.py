from flask import Flask, request, jsonify
from auth import auth_bp  # 导入登录蓝图


# 初始化Flask应用
app = Flask(__name__)

# 注册蓝图（将登录路由整合到主服务）
app.register_blueprint(auth_bp)

# 保留原有订单接口（可选，不影响登录测试）
inventory = {"book": 1000}
@app.route("/order", methods=["POST"])
def order():
    item = request.json.get("item")
    qty = request.json.get("qty", 1)
    if item not in inventory:
        return jsonify({"error": "不存在的商品"}), 400
    if inventory[item] < qty:
        return jsonify({"error": "库存不足"}), 400
    inventory[item] -= qty
    return jsonify({"success": True, "剩余库存": inventory[item]})

# 启动服务的入口
if __name__ == "__main__":
    app.run(debug=True, port=5000)  # 端口固定为5000，方便测试