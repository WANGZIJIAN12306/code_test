"""这是一个用于回文检测的模块。""" 

def is_palindrome(s):
    """
    判断一个字符串是否为回文。
    （忽略大小写和非字母数字字符）
    """
    processed_s = ''.join(filter(str.isalnum, s)).lower()
    
    if not processed_s: 
        return True
        
    return processed_s == processed_s[::-1]