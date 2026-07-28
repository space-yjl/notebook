from encodings import gbk

import pandas as  pd
import numpy as np

#python 原生空值
print(None,type(None))
# numpy空值
print(np.nan,type(np.nan))
# pandas空值
print(pd.NA,type(pd.NA))

# 判断空值
print(pd.isnull(pd.NA))
print(pd.isnull(np.nan))
print(pd.isnull(None))

print(pd.notnull(pd.NA))
print(pd.notnull(np.nan))
print(pd.notnull(None))

#查看缺失值个数
df = pd.read_csv('../python_data/survey_visited.csv',encoding  = 'gbk')
print(df.isnull().sum())
df.dropna(inplace=True)
print(df.isnull().sum())

# 填充缺失值
df = pd.read_csv('../python_data/survey_visited.csv',encoding  = 'gbk')
print(df.fillna(0)) # 填充0
print(df.ffill()) # 填充前一行数据
print(df.bfill()) # 填充后一行数据

# 先向前填充，再用向后填充（或者反过来也可以）
df_filled = df.ffill().bfill()
print(df_filled)