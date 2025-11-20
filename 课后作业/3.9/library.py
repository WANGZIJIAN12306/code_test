# file: library.py

class LibraryError(Exception):
    """自定义图书馆错误异常"""
    pass

# 假设的简单数据库
database = {
    "users": {
        "alice": {"is_active": True},
        "bob": {"is_active": False} # 假设Bob账户被禁用
    },
    "books": {
        "A901": {"title": "The Art of Testing", "stock": 5},
        "B002": {"title": "Python Basics", "stock": 0}, # 零库存
        "C003": {"title": "Unavailable Book", "stock": -1} # 非法库存
    }
}

def borrow_book(user_id, book_id, db=database):
    """
    图书管理系统的借书功能
    核心逻辑：用户是否存在 -> 图书是否可借 -> 库存减少
    """
    user = db["users"].get(user_id)
    book = db["books"].get(book_id)

    # 1. 检查用户是否存在或活跃
    if not user:
        raise LibraryError("用户不存在。")
    if not user.get("is_active", False):
        raise LibraryError("用户账户被禁用或不活跃。")

    # 2. 检查图书是否存在
    if not book:
        raise LibraryError("图书不存在。")
        
    # 3. 检查图书库存
    if book["stock"] <= 0:
        raise LibraryError("图书库存不足或不可借。")

    # 4. 执行借书操作 (库存减少)
    book["stock"] -= 1
    
    return True