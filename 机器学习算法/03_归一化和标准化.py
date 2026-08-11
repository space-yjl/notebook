from sklearn.preprocessing import MinMaxScaler
from sklearn.preprocessing import StandardScaler
#归一化
"""
归一化 就是将数据 按统一标准所辖 变成另一个数
公式
x_new = (x - x_min)/(x_max - x_min)
优点:计算简单 理解方便
缺点: 数据范围不同 数据离得越远 影响越大
"""

x_train = [
    [90,1,65],
    [80,2,75],
    [70,3,85],
]
print("原始数据:",x_train)
model = MinMaxScaler()
x_transform = model.fit_transform(x_train)
print(x_transform)

#标准化
"""
标准化 就是将数据 按均值和标准差所辖 变成 another num
公式:
x_new = (x - x_mean)/x_std  （x-平均值）/标准差
"""

"""
举例:

"""
print("原始数据:",x_train)
model = StandardScaler()
x_stander = model.fit_transform(x_train)
print(x_stander)