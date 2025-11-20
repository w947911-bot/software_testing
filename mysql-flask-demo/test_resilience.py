import requests
import subprocess
import time


def test_db_disconnection_resilience():
    # 停止MySQL容器
    subprocess.run(["docker", "stop", "mysql_db"], check=True)
    time.sleep(5)

    try:
        response = requests.get("http://localhost:5000/items")
        assert response.status_code in [500, 503], f"Expected error, got {response.status_code}"
        print("服务在数据库断开时返回错误，符合预期")
    finally:
        # 启动MySQL容器
        subprocess.run(["docker", "start", "mysql_db"], check=True)
        time.sleep(10)

        response = requests.get("http://localhost:5000/items")
        assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        print("数据库恢复后服务正常响应，符合预期")


if __name__ == "__main__":
    test_db_disconnection_resilience()