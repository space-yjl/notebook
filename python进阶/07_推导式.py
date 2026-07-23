"""
推导式
推导式（Comprehensions） 是一种极其优雅、Pythonic 的语法糖。
它的核心含义是：用一行代码，快速从一个可迭代对象（如列表、元组）生成一个新的数据结构（如列表、字典、集合）。

列表推导式
语法：[表达式 for 变量 in 可迭代对象 if 条件]
作用：生成一个新的列表。

字典推导式（Dictionary Comprehension）
语法：{键表达式: 值表达式 for 变量 in 可迭代对象 if 条件}

 集合推导式（Set Comprehension）
语法：{表达式 for 变量 in 可迭代对象 if 条件}

生成器表达式（Generator Expression）
语法：(表达式 for 变量 in 可迭代对象 if 条件)
作用：生成一个生成器对象（惰性计算，不立即生成所有数据，极其省内存）。
"""
# 列表推导式 生成一个偶数列表(常用)
list_info = [x for x in range(1,10) if x % 2 == 0]
print(list_info)

# 字典推导式 创建一个字典 x和x平方
dict_info = {x: x**2 for x in range(1,10)}
print(dict_info)
