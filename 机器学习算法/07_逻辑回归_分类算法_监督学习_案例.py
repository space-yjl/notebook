"""
逻辑回归
是什么？ 逻辑回归时一种分类任务算法 尤其擅长二分类问题 （分类算法）
能做什么？擅长二分类问题
逻辑回归 就是将线性回归的结果作为参数 传给sigmoid函数中。把连续线性值转化为0-1的概率值，然后人为设置阈值 后续可以做二分类任务

损失函数: 交叉熵函数 梯度下降法

"""

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

# 1. 准备数据
data = pd.read_csv('./data/breast-cancer-wisconsin.csv',sep=',')
print(data.shape)

#2.数据处理
# 2.1无效数据转化
data = data.replace('?',np.nan).dropna()
print(data.shape)

# 2.2获取特征指和标签
x = data.iloc[:,1:-1]
y = data.iloc[:,-1]
print(x.shape,y.shape)
#训练集切分 random_state 种子的设定可以使生成的准确率都一样
x_train,x_test,y_train,y_test = train_test_split(x,y,test_size=0.2, random_state=42)

#2.3特征化处理
scaler = StandardScaler()
x_train = scaler.fit_transform(x_train)
x_test = scaler.transform(x_test)

#3.准备模型
model = LogisticRegression()
model.fit(x_train,y_train)

#4.模型预测
y_predict = model.predict(x_test)
print(f"准确率:{accuracy_score(y_test,y_predict)}")