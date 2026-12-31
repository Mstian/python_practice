# 封装 继承 多态

# 需求
# 创建一个父类 Employee：
# 1. 初始化时传入 name、salary。
# 2. 使用 _salary 保存工资。
# 3. 使用 @property 提供工资读取。
# 4. 工资不能小于 0。

# 创建子类 Manager：
# 1. 继承 Employee。
# 2. 增加一个 bonus 属性。
# 3. 使用 super() 初始化父类。
# 4. 提供 get_total_salary()，返回工资加奖金。
# 创建子类 Developer：
# 1. 继承 Employee。
# 2. 增加 language 属性。
# 3. 提供 work() 方法，返回开发者正在使用什么语言工作。

  # super(self).__init__(*args))
class Employee():
    def __init__(self, name, salary):
      self.name = name
      if salary <=0:
        raise ValueError("salary金额必须大于0")
      self._salary = salary

    @property
    def salary(self):
      return self._salary
    
    # @salary.setter
    # def salary(self, value):
    #   self._salary = value


class Manager(Employee):
  def __init__(self, name, salary, bonus):
    super().__init__(name, salary)
    self.bonus = bonus
  
  def get_total_salary(self):
    return self.bonus + self.salary
  

class Developer(Employee):
  def __init__(self, name, salary,language ):
    super().__init__(name, salary)
    self.language = language

  def work(self):
    return "developer use " + self.language

        
manager = Manager(name = 'lucy', salary = 1000, bonus = 150)
dev = Developer('liliy', 1000,  "python")
# print(manager.get_total_salary()) 
print(dev.work()) 
