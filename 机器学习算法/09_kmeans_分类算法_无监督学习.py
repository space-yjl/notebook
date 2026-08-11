"""
是什么?
K-Means（K均值算法） 是机器学习中最经典、最常用的无监督学习算法。它的核心任务只有一个：聚类（Clustering）。
过程:
1.随机指定k个中心点
2.就近抱团(分配)
3.重新选队长(更新)
4.重复2-3
5.直到收敛
能做什么?

"""

# 导包
from sklearn.datasets import make_blobs
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
import matplotlib

matplotlib.use('TkAgg')
# 1.准备数据(特征2列和标签1列)
x, y = make_blobs(
    n_samples=1000,
    n_features=2,
    centers=[[-1, -1], [0, 0], [1, 1], [2, 2]],
    cluster_std=[0.4, 0.2, 0.2, 0.3]
)
print(x)
print(y)
print(x.shape)  # (1000, 2)
print(y.shape)  # (1000,)
# # 2.提前绘制散点图看看数据分布
# plt.scatter(x[:, 0], x[:, 1])
# plt.show()

model = KMeans(n_clusters=4)
y_pred = model.fit_predict(x)
# print(y_pred)

# 4.按照预测值通过颜色划分类别: 绘制散点图看看数据分布
plt.scatter(x[:, 0], x[:, 1], c=y_pred)
plt.show()
