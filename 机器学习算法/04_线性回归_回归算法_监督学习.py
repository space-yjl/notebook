from sklearn.linear_model import LinearRegression
#线性回归
"""
线性回归是数理统计中一种广泛使用的回归分析方法。简单来说，它是一种利用已知数据，来确定变量之间相互依赖的定量关系的统计方法。
它的核心思想是用一条直线（或高维空间中的超平面）来近似表示自变量和因变量之间的关系，从而通过已知数据预测未知的数据。
y = w'x + e
"""

x_train  = [[160],[170],[182],[175],[190]]
y_train = [65.0,70.0,80.0,75.0,90.0]

x_test = [[180]]
model = LinearRegression()
model.fit(x_train,y_train)
print(model.predict([[180]]))
print(f"斜率模型k为{model.coef_}")
print(f"截距模型b为：{model.intercept_}")
print(f"模型得分为:{model.predict(x_test)}")


#损失函数
"""
 ls  最小二乘法 解释: 它通过最小化“残差平方和”来求解模型参数
 mse 均方误差   误差平方后求平均。对异常值敏感，常用于模型训练时的优化目标。
 mae 均绝对误差  误差绝对值后求平均。直观易懂，单位与原数据一致，对异常值不敏感。
"""
