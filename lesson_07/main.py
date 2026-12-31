from service.order import calculate_order_total
from service.user import get_user,is_adult

orders = [
    {"id": 1, "amount": 100},
    {"id": 2, "amount": 200},
    {"id": 3, "amount": 300}
]


if  __name__ == "__main__":
  print(calculate_order_total(orders))

  print(get_user("11"))

  print(is_adult(20)) 

