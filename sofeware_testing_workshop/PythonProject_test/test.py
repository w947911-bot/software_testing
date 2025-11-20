# 要测试的简单函数
def add(a, b):
    return a + b

# 测试函数，函数名以 test_ 开头，pytest 会自动识别
def test_add():
    # 断言 1 + 2 的结果是否为 3
    assert add(1, 2) == 3
    # 断言 3 + 4 的结果是否为 7
    assert add(3, 4) == 7