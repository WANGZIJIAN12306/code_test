# file: test_palindrome.py

import pytest
from palindrome import is_palindrome

# 正常回文测试，覆盖分支 A 和 C
def test_valid_palindrome():
    # 包含大小写和标点符号，验证清理逻辑
    assert is_palindrome("A man, a plan, a canal: Panama") == True 

# 正常非回文测试，覆盖分支 A 和 C
def test_not_palindrome():
    assert is_palindrome("hello world") == False

# 边界测试：空字符串/仅含标点，覆盖分支 B
def test_empty_or_punct_string():
    # 逻辑分支 B：清理后为空串，应返回 True
    assert is_palindrome("") == True
    assert is_palindrome(".,!") == True 

# 仅数字回文测试
def test_numeric_palindrome():
    assert is_palindrome("12321") == True