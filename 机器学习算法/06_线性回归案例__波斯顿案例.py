import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import SGDRegressor, LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, root_mean_squared_error

#  1.准备数据
#  1.1 获取原始数据
data_url = "http://lib.stat.cmu.edu/datasets/boston"
raw_df = pd.read_csv(data_url, sep="\s+", skiprows=22, header=None)
data = np.hstack([raw_df.values[::2, :], raw_df.values[1::2, :2]])
target = raw_df.values[1::2, 2]

# 1.2数据切割
X_train, X_test, y_train, y_test = train_test_split(data, target, test_size=0.2)
# 1.3数据预处理
scaler = StandardScaler()
# 训练集 训练转换  测试集转换
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)
# 2.准备模型 （梯度下降）
model = SGDRegressor(loss="squared_error", learning_rate="invscaling", eta0=0.01)
# 3.模型训练
model.fit(X_train, y_train)
print(f"k参数:{model.coef_}")
print(f"截距:{model.intercept_}")
# 4.模型预测
y_predict = model.predict(X_test)
print(f"预测值:{y_predict}")

# 5.模型评估
print(f"MAE:{mean_absolute_error(y_test, y_predict)}")
print(f"MSE:{mean_squared_error(y_test, y_predict)}")
print(f"RMSE:{root_mean_squared_error(y_test, y_predict)}")
