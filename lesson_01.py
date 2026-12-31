# 环境、变量等
# name = "Python"
# print(f"hello,  {name}!")
# a = 10
# b = 20
# print("a  + b = ", a + b)

# name = "test"
# age = 19
# print(name)
# print(age)
# print(type(name))
# print(type(age))

# a = 'name'

# print(type(a))

# a = 12

# print(type(a))


# boolA = True

# print(boolA)


# listA = ['1','2', '3']

# listA[1] = '22'
# print(listA)


# dictA = {"a": 1, "b": 2}

# print(dictA)


# age = 20
# score = 100

# if(not age >=18):
#   print('111')
# else: 
#   print('222')


# users = ['lily', 'lucy', 'hack', 'bob']

# if('lily' in users):
#   print('lily in users')

# lily = None
# if(lily is None):
#   print('lily  is None') 

# users = ['lily', 'lucy', 'hack', 'bob']
# for user in  users:
#   print(user)

# for i in range(5):
#   print(i)

# count = 0
# while count  <= 10:
#   print(count)
#   count += 1


# for  i in  range(10):
#   if (i == 5):
#     break;
#   print(i)

# for  i in  range(10):
#   if (i == 5):
#     continue;
#   print(i)


user = {
  "name": 'lucy',
  "age": 12,
  "isGirl": True
}

# for key in user:
#   print(user[key])

 
# for item in user.values():
#   print(item)
    
# for key, value in user.items():
#   print(key , value)


# numbers = [1,2,3,4,5]

# result = []

# for item in numbers:
#   result.append(item  * 2)
# print(result)

# result =  [num * 2 for num in numbers]

# result = [num for num in numbers if num % 2 == 0]

# print(result)

users = [
    {"name": "张三", "age": 18},
    {"name": "李四", "age": 25},
    {"name": "王五", "age": 30},
    {"name": "赵六", "age": 16}
]

names = []

# for item in users:
#   names.append(item['name'])
# print(names);

names = [ item['name'] for item in users if (item['age'] > 18) ]

print(names)