"""
元组是不可变类型，内部可存储任意类型 一般都存储同类型
()包裹
有正索引和负索引
正索引从0 左边
负索引从-1 右边
"""

# 01定义
tuple_empty= ()
tuple_info = (1, 2, 3, 'hello', True)
#转化字符串为列表
tuple_info2 = tuple('hello')
print(tuple_empty,tuple_info2,tuple_info)

#02列表查询相关操作
#获取元素
print(tuple_info[0])
print(tuple_info[-1])
print(tuple_info[0:3])
#获取索引位置
print(tuple_info.index('hello'))
#判断元素是否存在
print('hello' in tuple_info)
#获取元素出现的次数
#1在python判断的时候为true 0为false
print(1== True)
print(0== False)
print(tuple_info.count(1))
#获取列表长度
print(len(tuple_info))

#todo: 元组没有增删改 操作  元组是不可变类型
#todo: 元组单元素定义时必须加逗号 比如 a=(1,)