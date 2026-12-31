# 函数

# def add(a,b):
#   return a+b

# sum = add(1,2)

# print(sum)
# 如果没有写return 返回的是None
# 1. 位置参数
# def hasName(name):
#   return "my name is " + name

# output = hasName('lily')

# print(output)
# 2. 关键字参数

# def intro(name, age):
#   print(f"我叫{name}，今年{age}岁")
# # intro('lucy', 12)

# intro(age = 13, name = 'ao')

# 不定数量位置参数 tuple
# def checkArgs(*args):
#   print(args);

# checkArgs(1,2,3,2)

# 不定数量关键字参数 dict
# def checkKwArgs(**args):
#   print(args);

# checkKwArgs(name='lucy', age=12)



# 练习1
# 定义一个函数 calculate(a, b, operator)。

# 要求：
# - operator 为 +，返回加法结果。
# - operator 为 -，返回减法结果。
# - operator 为 *，返回乘法结果。
# - operator 为 /，返回除法结果。
# - 除数为 0 时，返回错误提示。
# - 不支持的运算符返回错误提示。
# print(calculate(10, 5, "+"))  # 15
# print(calculate(10, 5, "*"))  # 50

def calculate(a, b, operator):
  if(operator == '+'):
    return a + b
  elif (operator == '-'):
    return a - b
  elif (operator == '*'):
    return a * b
  elif (operator == '/'):
    if(b == 0):
      return "除数为 0"
    return a / b
  else:
      return '不支持的运算符'

res = calculate(1,2,'+')

# print(res);

# 2、

# 1. 姓名和年龄必填。
# 2. role 默认是普通用户。
# 3. 返回一个用户字典。
# 4. 年龄小于 18 岁时返回错误提示。

def register(name, age, role="user"):
  if (not name or not age):
    return 'name and age is required'
  if(age < 18):
    return 'age must bigger than 18'
  return {
    "name":name,
    "age": age,
    "role": role
  }

# res = register(name='lucy', age = 19)
# print(res)



# 3、
# # 1. 接收任意数量的订单金额。
# 2. 计算总金额。
# 3. 返回总金额。

def calculate_total(*args):
  total = 0

  for item in args:
    total += item
  return total

res = calculate_total(1,2,3)

# print(res)


# 4
def create_order(**kwargs):
  return kwargs

print(create_order(name = 'aaa', age = 13, orderStatus="paid"))



orders = [
    {"id": 1001, "amount": 100, "status": "paid"},
    {"id": 1002, "amount": 200, "status": "unpaid"},
    {"id": 1003, "amount": 300, "status": "paid"},
    {"id": 1004, "amount": 150, "status": "paid"},
    {"id": 1005, "amount": 500, "status": "unpaid"}
]

# 任务一： 定义 get_paid_orders(orders)，返回所有已支付订单。

# 任务二： 定义 get_total_amount(orders)，返回已支付订单总金额。

# 任务三： 定义 get_order_ids(orders)，返回所有已支付订单的 ID。

# 任务四： 定义 get_order_stats(orders)，返回：
# {
#     "paid_count": 3,
#     "paid_amount": 550,
#     "paid_order_ids": [1001, 1003, 1004]
# }

def get_paid_orders(orders):
  paidOrder = []
  for item in orders:
    if item['status'] == 'paid':
      paidOrder.append(item)
  return paidOrder

def get_total_amount(orders):
  paidOrders = get_paid_orders(orders)
  sum = 0
  for item in paidOrders:
    sum += item['amount']
  return sum

def get_order_ids(orders):
  paidOrders = get_paid_orders(orders)
  ids = []
  ids = [item['id'] for item in paidOrders]
  return ids

def get_order_stats(orders):
  return {
    "paid_count":len(get_paid_orders(orders)),
    "paid_amount": get_total_amount(orders),
    "paid_order_ids":get_order_ids(orders)
  }

res = get_order_stats(orders)

print(res)