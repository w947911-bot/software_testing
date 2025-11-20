import requests
import time


def test_long_running_reliability():
    start_time = time.time()
    success_count = 0
    error_count = 0

    for i in range(1000):
        try:
            response = requests.post(
                "http://localhost:5000/items",
                json={"name": f"TestItem{i}", "price": 10.0}
            )
            if response.status_code == 200:
                success_count += 1
            else:
                error_count += 1
                print(f"Request {i} failed with status {response.status_code}")
        except Exception as e:
            error_count += 1
            print(f"Request {i} threw exception: {str(e)}")

        time.sleep(0.01)

    duration = time.time() - start_time
    print(f"测试完成，总时长：{duration:.2f}秒")
    print(f"成功请求：{success_count}，失败请求：{error_count}")
    assert error_count == 0, "存在失败请求，可靠性测试未通过"


if __name__ == "__main__":
    test_long_running_reliability()