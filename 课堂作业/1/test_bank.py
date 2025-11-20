import pytest
from bank import transfer  # 确保从 bank.py 导入 transfer 函数

# 测试点1：跨用户正常转账
def test_transfer_normal():
    a = {"balance": 100}
    b = {"balance": 50}
    assert transfer(a, b, 30) == True
    assert a["balance"] == 70
    assert b["balance"] == 80

# 测试点2：负数金额
def test_transfer_negative():
    a, b = {"balance": 100}, {"balance": 50}
    # 验证当转账金额为负数时，是否会按预期引发 ValueError
    with pytest.raises(ValueError, match="转账金额必须为正数"):
        transfer(a, b, -10)

# 测试点3：余额不足
def test_transfer_insufficient_balance():
    a, b = {"balance": 20}, {"balance": 50}
    # 验证当余额不足时，是否会按预期引发 ValueError
    with pytest.raises(ValueError, match="余额不足"):
        transfer(a, b, 50)