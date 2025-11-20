def transfer(accountA, accountB, amount):
    """
    执行转账
    :param accountA: 转出账户 (字典)
    :param accountB: 转入账户 (字典)
    :param amount: 转账金额
    """
    if amount <= 0:
        raise ValueError("转账金额必须为正数")
    
    if accountA['balance'] < amount:
        raise ValueError("余额不足")
    
    accountA['balance'] -= amount
    accountB['balance'] += amount
    return True