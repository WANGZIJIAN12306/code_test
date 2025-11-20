# test_add.py
from add import add

def test_add_positive_numbers():
    """测试两个正数相加"""
    assert add(2, 3) == 5

def test_add_negative_number():
    """测试包含负数的情况"""
    assert add(5, -3) == 2