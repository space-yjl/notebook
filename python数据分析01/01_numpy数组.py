
import numpy as np
"""
数组:
1. 数组创建  从列表或元组创建数组。
2. 数组操作
3. 数组转换
"""

# 创建数组
a = np.array([1, 2, 3, 4, 5])
print(a)
print(type(a))

b = np.array([[1, 2, 3], [4, 5, 6]])
print(b)
print(type(b))

# 创建数组
c = np.arange(1, 10)
print(c)
d = np.arange(1, 10, 2)
print(d)

#数组运算
print(a+2)
print(a-2)
print(a*2)
print(a%2)
print(a**2)

#数学函数
print(np.sin(a)) # sin
print(np.cos(a)) # cos
print(np.tan(a)) # tan

print(np.abs(a)) # 绝对值
print(np.floor(a)) # 向下取整
print(np.ceil(a)) # 向上取整
print(np.round(a)) # 四舍五入

# 聚合函数
print(a.sum())
print(a.min())
print(a.max())
print(a.mean()) # 平均值
print(a.std()) # 标准差

# 数组基础操作 新增元素
a = np.array([1, 2, 3, 4, 5])
a = np.append(a, 6)
print(a)
a = np.insert(a, 0, 0)
print(a)
a = np.delete(a, 0)
print(a)
a = np.delete(a, [0, 1])
print(a)
a = np.delete(a, slice(0, 2)) # 切片
print(a)

