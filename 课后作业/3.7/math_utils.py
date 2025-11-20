def check_parity(number):
    """检查数字是正偶数、负偶数还是奇数"""
    if number > 0 and number % 2 == 0:  # 分支 A: 正偶数
        return "Positive and Even"
    elif number < 0 and number % 2 == 0: # 分支 B: 负偶数
        return "Negative and Even"
    else:  # 分支 C: 奇数 (包括 0 和负奇数)
        return "Odd or Zero"