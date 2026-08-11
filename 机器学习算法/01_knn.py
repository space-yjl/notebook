# 导包 knn分类模型
from sklearn.neighbors import  KNeighborsClassifier
from sklearn.neighbors import  KNeighborsRegressor

#准备数据
x_train = [[0],[1],[2],[3]]
x_test = [[4]]

"""
分类模型  多数表决
"""
#摩西数据标签
y_train = [0,0,0,1]
#求y标签 n_neighbors 指空间最近的三个 然后做多数表决
model = KNeighborsClassifier(n_neighbors=3)
model.fit(x_train,y_train)
y_test = model.predict(x_test)
print(y_test)


"""
回归模型 取平均值
"""
mode2 = KNeighborsRegressor(n_neighbors=3)
mode2.fit(x_train,y_train)
y_test = mode2.predict(x_test)
print(y_test)
