# 1. 初始化时传入 username 和 balance。
# 2. 提供 deposit(amount) 方法，用于存款。
# 3. 提供 withdraw(amount) 方法，用于取款。
# 4. 余额不足时，抛出 ValueError("余额不足")。
# 5. 提供 get_balance() 方法，返回当前余额。
class BankAccount:
  def  __init__(self, username, balance=0):
    self.username = username
    self.balance = balance

  def deposit(self, amount):
    self.balance += amount

  def withdraw(self,  amount):
    if amount <= 0:
        raise ValueError("取款金额必须大于0")

    if amount > self.balance:
        raise ValueError("余额不足")

    self.balance -= amount

  def get_balance(self):
    return self.balance

account = BankAccount("张三", 1000)

account.deposit(500)
account.withdraw(200)

print(account.get_balance())