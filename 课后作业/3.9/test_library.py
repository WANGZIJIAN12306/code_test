# file: test_library.py

import pytest
from library import borrow_book, LibraryError

# 在每个测试运行前，重置数据库状态，确保测试彼此独立
@pytest.fixture(autouse=True)
def setup_database():
    from library import database
    # 使用深拷贝确保每次测试都有原始状态
    original_database = {
        "users": {
            "alice": {"is_active": True},
            "bob": {"is_active": False}
        },
        "books": {
            "A901": {"title": "The Art of Testing", "stock": 5},
            "B002": {"title": "Python Basics", "stock": 0},
            "C003": {"title": "Unavailable Book", "stock": -1}
        }
    }
    database.clear()
    database.update(original_database)

# UT-1: 正常借阅 (成功路径)
def test_borrow_normal():
    from library import database
    initial_stock = database["books"]["A901"]["stock"]
    
    assert borrow_book("alice", "A901") == True
    
    # 验证库存是否正确减少
    assert database["books"]["A901"]["stock"] == initial_stock - 1

# UT-2: 异常：用户不存在
def test_borrow_user_not_exist():
    with pytest.raises(LibraryError, match="用户不存在"):
        borrow_book("charlie", "A901")

# UT-3: 异常：图书不存在
def test_borrow_book_not_exist():
    with pytest.raises(LibraryError, match="图书不存在"):
        borrow_book("alice", "Z999")

# UT-4: 异常：库存不足 (stock == 0)
def test_borrow_insufficient_stock():
    with pytest.raises(LibraryError, match="图书库存不足或不可借"):
        borrow_book("alice", "B002")

# UT-5: 异常：用户账户被禁用 (is_active == False)
def test_borrow_inactive_user():
    with pytest.raises(LibraryError, match="用户账户被禁用或不活跃"):
        borrow_book("bob", "A901")

# UT-6 (额外)：异常：非法库存 (stock < 0)
def test_borrow_illegal_stock():
    with pytest.raises(LibraryError, match="图书库存不足或不可借"):
        borrow_book("alice", "C003")