

# 要求：
# 1. 从字典中获取 age。
# 2. 如果没有 age，返回 "年龄字段不存在"。
# 3. 如果 age 不是数字，返回 "年龄格式错误"。
# 4. 如果年龄小于 0，返回 "年龄不能小于0"。
# 5. 其他情况返回年龄。

# user1 = {"name": "张三", "age": 20}
# user2 = {"name": "李四"}
# user3 = {"name": "王五", "age": "abc"}
# user4 = {"name": "赵六", "age": -1}

# def get_user_age(user):
#   age =  user.get('age')
#   if age == None:
#     return '年龄字段不存在'
#   if not isinstance(age, (int, float)) and isinstance(age, (bool)):
#     return "年龄格式错误"
#   if age < 0:
#     return "年龄不能小于0"
#   return age

# def get_user_age(user):
#     age = user.get('age')

#     if age is None:
#         return '年龄字段不存在'

#     if not isinstance(age, (int, float)) or isinstance(age, bool):
#         return '年龄格式错误'

#     if age < 0:
#         return '年龄不能小于0'

#     return age


# def register_user(name, age):
#     # 1. name 为空，抛出 ValueError("用户名不能为空")
#     # 2. age 不是整数，抛出 TypeError("年龄必须是整数")
#     # 3. age 小于 18，抛出 ValueError("年龄必须满18岁")
#     # 4. 正常情况下返回用户信息字典
#     if name is None:
#       raise ValueError("用户名不能为空")
#     if not isinstance(age, int) or isinstance(age, bool):
#       raise TypeError("年龄必须是整数")
#     if age < 18:
#       raise ValueError("年龄必须满18岁")
#     return {
#       "name": name,
#       "age": age
#     }


try:
    raise ValueError("A")
    print("B")

except ValueError:
    print("C")

finally:
    print("D")