# tests/test_seat_lock.py

from app.seat_lock import SeatLockSystem  # <-- 确保只导入这个被测类
import time
import pytest
from selenium.webdriver.chrome.service import Service 

# 假设 ChromeDriver 在根目录，虽然这个文件不需要用到 driver fixture，
# 但为了代码完整性，我们保留 Pytest 和 time 的导入。

# --- TC-001: 成功锁定座位 ---
def test_lock_success():
    """测试用例 1: 确保新的座位可以成功锁定"""
    # 1. 准备 (Arrange)
    system = SeatLockSystem()
    # 2. 执行 (Act) & 断言 (Assert)
    assert system.lock("B5", "test_user_01") == True
    assert system.is_locked("B5") == True

# --- TC-002: 锁定失败 (已被占用) ---
def test_lock_fail_if_occupied():
    """测试用例 2: 确保已锁定的座位不能被重复锁定"""
    system = SeatLockSystem()
    system.lock("C3", "user_a")
    # 尝试用另一个用户锁定
    assert system.lock("C3", "user_b") == False
    assert system.is_locked("C3") == True

# --- TC-003: 超期释放 ---
def test_lock_and_expire():
    """测试用例 3: 模拟座位过期后，锁定状态变为 False"""
    s = SeatLockSystem()
    s.lock("A1", "user1")
    
    # 手动将过期时间设为过去 (模拟时间流逝)
    s.locked_seats["A1"]["expire"] = time.time() - 1 
    
    # 检查锁定状态，此时应为 False
    assert s.is_locked("A1") is False

# --- TC-004: 超期后重新锁定 ---
def test_relock_after_expire():
    """测试用例 4: 模拟座位过期后，可以被另一个用户重新锁定"""
    s = SeatLockSystem()
    s.lock("A1", "user1")
    
    # 模拟过期
    s.locked_seats["A1"]["expire"] = time.time() - 1 
    
    # 尝试用新用户锁定
    s.lock("A1", "user2")
    assert s.is_locked("A1") == True