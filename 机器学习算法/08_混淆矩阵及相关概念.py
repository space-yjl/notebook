"""
混淆矩阵 一个由
正正 正反   |    tp tn
反正 反反   |    fp fn
组成的2*2的矩阵  其中涉及到逻辑回归的 准确率 精确率 召回率

整体预测正确的比例。
准确率: (正正+反反)/(四个相加)
(TP + TN) / (TP + FP + FN + TN)

在模型预测为正的样本中，到底有多少是真正的正样本？
精确率: 正正/(正正+反正)
TP / (TP + FP)

在真实为正的样本中，模型成功找出了多少？
召回率: 正正/(正正+正反)
TP / (TP + FN)

精确率和召回率的调和平均数
f1= 2* (精确*召回)/(精确+召回)
"""

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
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



from sklearn.metrics import confusion_matrix, accuracy_score, precision_score, recall_score, f1_score, \
    classification_report
print("混淆矩阵:",confusion_matrix(y_test,y_predict))
#召回率
print(f"召回率:{recall_score(y_test,y_predict,pos_label=4)}")
#精确率
print(f"精确率:{precision_score(y_test,y_predict,pos_label=4)}")
#f1
print(f"f1:{f1_score(y_test,y_predict,pos_label=4)}")
#准确率
print(f"准确率:{accuracy_score(y_test,y_predict)}")

