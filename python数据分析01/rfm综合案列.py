import pandas as pd
import numpy as np
from matplotlib import pyplot as plt

"""
RFM模型是衡量客户价值和客户创利能力的经典工具。它通过最近一次消费 (Recency)、消费频率 (Frequency)、消费金额 (Monetary)
 三个核心指标对客户进行打分和分群，从而制定精细化运营策略
"""

#最近一次交易日期：： R值（Recency）
#交易总次数：F值（Frequency）
#交易总金额：M值（Monetary

df = pd.read_excel('../python_data/sales_test.xlsx',index_col="USERID")
# print( df.head())
df = df.dropna(how="all")
#获取每个用户最新购买时间 ，购买频率，购买金额
df_f = df["ORDERID"].groupby("USERID").count()
df_r = df["ORDERDATE"].groupby("USERID").max()
df_m = df["AMOUNTINFO"].groupby("USERID").sum()

print(df_f)
print(df_r)
print(df_m)

#分别计算frm分数
df_f = pd.cut(df_f,bins=5,labels=[1,2,3,4,5])
df_m = pd.cut(df_m,bins=5,labels=[1,2,3,4,5])
base_date = pd.to_datetime("2022-01-01")
r_days = ( df_r - base_date ).dt.days
print(r_days)
df_r = pd.cut(r_days,bins=5,labels=[1,2,3,4,5])

#合并分数
df_rfm = pd.concat([df_f,df_r,df_m],axis=1,keys=["F","R","M"])
print(df_rfm)
#加权得分
df_rfm["score"] = df_rfm["F"].cat.codes*0.4 + df_rfm["R"].cat.codes*0.3 + df_rfm["M"].cat.codes*0.3
print(df_rfm)

#保存
df_rfm.to_excel("../python_data/rfm.xlsx")

bin = [0,2,4,5]
labels = ["Low","Middle","High"]
df_rfm["客户分类"] = pd.cut(df_rfm["score"],bins=bin,labels=labels)
#绘制

df_rfm["客户分类"].value_counts().plot(kind="pie")
plt.title("客户分类")
plt.xlabel("会员等级")
plt.ylabel("会员数量")
plt.grid()
plt.show()


