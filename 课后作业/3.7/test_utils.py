import pytest
from math_utils import check_parity # 假设您已将函数保存在 math_utils.py

# UT-1: 覆盖 分支 A (正偶数)
def test_positive_even():
    # 断言：4 应该是 "Positive and Even"
    assert check_parity(4) == "Positive and Even"

# UT-2: 覆盖 分支 B (负偶数)
def test_negative_even():
    # 断言：-6 应该是 "Negative and Even"
    assert check_parity(-6) == "Negative and Even"

# UT-3: 覆盖 分支 C (奇数/零)
def test_odd_or_zero():
    # 断言：5 应该是 "Odd or Zero"
    assert check_parity(5) == "Odd or Zero"
    # 增加对 0 的测试，确保 else 分支的覆盖率更稳健
    assert check_parity(0) == "Odd or Zero"