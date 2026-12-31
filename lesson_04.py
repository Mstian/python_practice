# users = [
#     {"id": 1, "name": "张三", "age": 20, "role": "admin"},
#     {"id": 2, "name": "李四", "age": 17, "role": "user"},
#     {"id": 3, "name": "王五", "age": 25, "role": "admin"},
#     {"id": 4, "name": "赵六", "age": 30, "role": "user"}
# ]

# users_admin = [
#   item['name']
#   for item in users
#   if item['role'] == 'admin'
# ]
# print(users_admin)

# user = {
#     "name": "张三",
#     "age": 20
# }

# print(user["name"])
# print(user.get("email"))
# print(user.get("email", "暂无邮箱"))

# extra = {
#   "email": '111@qqq.com'
# }


# all = {
#   **user,
#   **extra
# }

# all = user | extra

# print(all)

# users = [
#     {"id": 1, "name": "张三"},
#     {"id": 2, "name": "李四"},
#     {"id": 3, "name": "王五"}
# ]

# user_map = {
#   item['id']:item['name']
#   for item in users
# }

# print(user_map)
user = {
    "name": "张三",
    "info": {
        "age": 20
    }
}

user2 = user.copy()

user2['name'] = 'lisi'

user2["info"]["age"] = 90
print(user)

print(user2)

import copy
user3 = copy.deepcopy(user)

user3["info"]["age"] = 10

print(user3)
