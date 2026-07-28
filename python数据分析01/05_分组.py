import numpy as np
import pandas as pd

df = pd.read_csv('../python_data/gapminder.tsv',sep='\t',encoding='gbk')
print(df.head())
#todo： 每个国家的平均年龄
s= df.groupby('country')['lifeExp'].mean()
print(s)
m = df.groupby(['country']).agg({
    'lifeExp':'mean',})
print(m)
#todo：求每年各个国家的平均年龄和最高gdp
a = df.groupby(['country']).agg({
    'lifeExp':'mean',
    'gdpPercap':'max',

})
print(a)
#todo: 1952年的平均寿命
# 筛选1952年的数据
df_1952 = df[df['year'] == 1952]

# 使用 'mean' 计算平均值
print(df_1952.agg({"lifeExp": "mean"}))
