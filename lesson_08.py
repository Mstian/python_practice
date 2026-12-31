# JOSN


import json


# DICT TO JSON
# dict 转json字符串
# user = {
#     "id": 1001,
#     "name": "张三",
#     "age": 20,
#     "is_admin": True
# }
# result = json.dumps(user, ensure_ascii=False, indent=2)


# json文件写入 dump

# with open("test.json", "w", encoding="utf-8")  as f:
#   json.dump(
#     user,
#     f,
#     ensure_ascii = False,
#     indent=4
#   )


# # json文件读取 load

# with open("test.json", "r", encoding = "utf-8") as f:
#   user = json.load(f)

# print(user)

# print(type(result))

# json字符串转字典

# json.loads()
# json_str = '{"id": 1001, "name": "张三", "age": 20}'

# user = json.loads(json_str)

# print(user)
# print(type(user))



# 练习
# 保存用户 读取用户 新增用户

users = [
    {"id": 1, "name": "张三", "age": 20},
    {"id": 2, "name": "李四", "age": 25},
    {"id": 3, "name": "王五", "age": 30}
]


def save_user(users):
  with open('users.json', 'w', encoding="utf-8") as f:
    json.dump(
      users,
      f,
      ensure_ascii=False,
      indent=2
    )

def read_user():
  try:
    with open('users.json', 'r', encoding="utf-8") as f:
      return user = json.load(f)
  except FileNotFoundError:
      return
 

def add_user(user):
  if not isinstance(user, dict) or not user:
    raise ValueError("user is invalid")
  user_all_json_list = read_user()
  user_all_json_list.append(user)
  # with open('users.json', "w",  encoding="utf-8") as f: 
  #   json.dump(
  #     user_all_json_list,
  #     f,
  #     ensure_ascii=False,
  #     indent=2
  #   )
  save_user(user_all_json_list)
  return user_all_json_list


save_user(users)

# print(read_user())

print(add_user({
  "name": 'test',
  "id": 4,
  "age": 99
}))