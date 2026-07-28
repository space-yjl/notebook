# TODO 需求: 获取中美日三个国家GDP数据,并绘制每年变化折线图
# 1.导包
import matplotlib.pyplot as plt
import pandas as pd
# 解决个别版本show()无法展示图的问题
import matplotlib
from networkx.algorithms.bipartite import color

matplotlib.use('TkAgg')
# 解决中文乱码问题
plt.rcParams['font.sans-serif'] = ['SimHei']

#读取数据
df = pd.read_csv ("../python_data/1960-2019全球GDP数据.csv",encoding="gbk",sep=",")

#了解数据
# 查看数据行数和列数
print(df.shape)
# 查看维度
print(df.ndim)
# 查看前5行数据
print(df.head(5))
# 查看最后5行数据
print(df.tail(5))
# 查看列名
print(df.columns)
# 查看各列的个数
print(df.count())
# 查看数据信息
print(df.info())


# 5.数据分析
# todo 需求1: 先查询中美日的gdp数据
df_cn = df[df['country'] == '中国']
df_us = df[df['country'] == '美国']
df_jan = df[df['country'] == '日本']

# todo 需求2: 把年份作为索引列
df_cn = df_cn.set_index('year')
df_us = df_us.set_index('year')
df_jan = df_jan.set_index('year')


# todo 需求3: 把GDP列名依次修改为中国,美国,日本
df_cn = df_cn.rename(columns={'GDP':'中国'})
df_us = df_us.rename(columns={'GDP':'美国'})
df_jan = df_jan.rename(columns={'GDP':'日本'})
print(df_cn)
print(df_us)
print(df_jan)

# todo 需求4: 可视化展示中美日的每年变化折线
plt.title('中国、美国、日本GDP折线图')
plt.plot(df_cn['中国'],label='中国',color = 'red')
plt.plot(df_us['美国'],label='美国',color = 'blue')
plt.plot(df_jan['日本'],label='日本',color = 'green')
plt.legend()
plt.show()