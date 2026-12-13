from calculator import add, multiply

def test_add_positive():
    assert add(2, 3) == 5

def test_add_negative():
    # 使用 assert 验证 add(-1, 1)的结果等于 0
    assert add(-1, 1) == 0

def test_multiply_positive():
    assert multiply(3, 4) == 12

def test_multiply_zero():
    # 故意把期望值写错，用于验证 GitHub Actions 能捕获测试失败
    assert multiply(2, 0) == 1