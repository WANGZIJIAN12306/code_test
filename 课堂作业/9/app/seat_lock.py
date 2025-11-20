# app/seat_lock.py (修正后，只包含 SeatLockSystem 类)

class SeatLockSystem:
    def __init__(self):
        # locked_seats 存储已锁定座位的 user 和 expire (过期时间)
        self.locked_seats = {}
        self.timeout = 60 # 默认超时时间 60 秒

    def lock(self, seat_id, user):
        import time
        now = time.time()
        
        # 检查座位是否已锁定且未过期
        if seat_id in self.locked_seats and self.locked_seats[seat_id]['expire'] > now:
            return False
        
        # 锁定座位，设置过期时间
        self.locked_seats[seat_id] = {'user': user, 'expire': now + self.timeout}
        return True

    def is_locked(self, seat_id):
        import time
        now = time.time()
        
        # 检查座位是否在 locked_seats 且未过期
        if seat_id in self.locked_seats and self.locked_seats[seat_id]['expire'] > now:
            return True
        
        return False