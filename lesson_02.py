# 数据类型
# 练习 1：成绩等级判断
# 简单

# 定义一个变量 score = 85。

# 根据分数输出：
# - 90 分以上：优秀
# - 80～89：良好
# - 60～79：及格
# - 60 以下：不及格

# score = 85

# if (score >  90):
#   print('优秀')
# elif (score > 80 and score < 89 ):
#   print('良好')
# elif (score > 60 and score  < 79):
#   print('及格')
# elif (score <  60):
#   print('不及格')


# users = [
#     {"name": "张三", "age": 18},
#     {"name": "李四", "age": 25},
#     {"name": "王五", "age": 16},
#     {"name": "赵六", "age": 32},
#     {"name": "孙七", "age": 15}
# ]

# 1. 遍历所有用户。
# 2. 筛选出年龄大于等于 18 岁的用户。
# 3. 将符合条件的用户姓名放入一个新列表。
# 4. 打印新列表。
# 5. 使用列表推导式再实现一次。

# newUsersNames = [item['name'] for item in users if(item['age'] >=18)]

# for item in users:
#   if(item['age'] >= 18):
#     newUsersNames.append(item['name'])
# print(newUsersNames);
    

orders = [
    {"id": 1001, "amount": 100, "status": "paid"},
    {"id": 1002, "amount": 200, "status": "unpaid"},
    {"id": 1003, "amount": 300, "status": "paid"},
    {"id": 1004, "amount": 150, "status": "paid"},
    {"id": 1005, "amount": 500, "status": "unpaid"}
]

# 1. 统计已支付订单数量。
# 2. 统计已支付订单总金额。
# 3. 提取所有已支付订单的 ID。
# 4. 打印统计结果。

paidCount = 0

paidAmount = 0

paidIds = []

for item in orders:
  if (item['status'] == 'paid'):
    paidCount  += 1
    paidAmount += item['amount']

paidIds = [item['id'] for item in orders if (item['status']  == 'paid')]

print(paidCount)
print(paidAmount)
print(paidIds)