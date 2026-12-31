# def logger(func):
#   def wrapper(*args, **kwargs):
#     print('日志开始')
#     func(*args, **kwargs)
#     print('日志结束')

#   return wrapper

# @logger
# def add(a,  b):
#   return a + b

# add(1, 2)

# @permission_required("admin")
# def delete_user(user, user_id):
#     return f"删除用户：{user_id}"


# @permission_required("manager")
# def approve_order(user, order_id):
#     return f"审批订单：{order_id}"


# 规则：
# 1. 装饰器接收一个角色参数。
# 2. 执行函数前检查用户的 role。
# 3. 角色匹配，正常执行原函数。
# 4. 角色不匹配，抛出 PermissionError("权限不足")。
# 5. 使用 functools.wraps。
# 6. 使用 *args 和 **kwargs 保留函数参数传递能力。


# print(delete_user(admin, 1001))
# print(approve_order(manager, 2001))

# # 下面这句应该抛出 PermissionError
# print(delete_user(user, 1002))


from functools import wraps
def permission_required(role):
  def outer(func):
    @wraps(func)
    def inner(user, *args, **kwargs):
      if role == user['role']:
        return func(user, *args, **kwargs)
      else:
        raise PermissionError("权限不足")
    return inner
  return outer
          
          
@permission_required("admin")
def delete_user(user, user_id):
    return f"删除用户：{user_id}"


@permission_required("manager")
def approve_order(user, order_id):
    return f"审批订单：{order_id}"

admin = {"name": "张三", "role": "admin"}
manager = {"name": "李四", "role": "manager"}
user = {"name": "王五", "role": "user"}

print(delete_user(admin, 1001))
print(approve_order(manager, 2001))
print(approve_order(user, 2001))
