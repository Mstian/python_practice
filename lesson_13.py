logs = [
    {"type": "login", "ip": "192.168.1.1"},
    {"type": "permission", "ip": "192.168.1.2"},
    {"type": "malicious_ip", "ip": "10.10.10.10"},
    {"type": "image_update", "ip": "192.168.1.3"},
    {"type": "malicious_ip", "ip": "10.10.10.20"}
]

def log_generator(logs):
    for item in logs:
      yield item


# - 使用 for 循环遍历日志生成器。
# - 统计日志总数。
# - 统计恶意 IP 数量。
# - 收集所有恶意 IP 地址。
# - 返回一个字典。

def analyze_logs(logs):
  count = 0
  eval_ip_count = 0
  eval_ip_address  = []
  for item in logs:
    count += 1
    if item['type'] == "malicious_ip":
      eval_ip_count += 1
      eval_ip_address.append(item['ip'])

  return {
    "count": count,
    "eval_ip_count": eval_ip_count,
    "eval_ip_address": eval_ip_address
  }
        


result = analyze_logs(log_generator(logs))
print(result)