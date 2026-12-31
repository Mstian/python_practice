users = [
    {"id": 1, "name": "张三", "age": 20, "role": "admin"},
    {"id": 2, "name": "李四", "age": 17, "role": "user"},
    {"id": 3, "name": "王五", "age": 25, "role": "admin"},
    {"id": 4, "name": "赵六", "age": 30, "role": "user"},
    {"id": 5, "name": "钱七", "age": 22, "role": "admin"}
]

def get_admin_names(args):
  admin_names = [
    item['name']
    for item in args
    if item['role'] == 'admin'
  ]
  return admin_names

def get_user_map(args):
  user_map = {
    item["id"]:item["name"]
    for item in args
  }
  return user_map

def get_adult_users(args):
  adilt_users = [
    item
    for item in args
    if item['age'] >= 18
  ]
  return adilt_users


old_ids = [1, 2, 3, 4]
new_ids = [3, 4, 5, 6]

def compare_user_ids(old_ids, new_ids):

  user_ids = {
    "common": sorted(set(old_ids) & set(new_ids)),
    "only_old":sorted(set(old_ids) - set(new_ids)),
    "only_new":sorted(set(new_ids) - set(old_ids)),
  }

  return user_ids

# {
#     "common": [],     # 两边都有
#     "only_old": [],   # 只有旧数据有
#     "only_new": []    # 只有新数据有
# }