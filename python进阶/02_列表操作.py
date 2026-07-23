"""
列表是可变类型，内部可存储任意类型 一般都存储同类型
[]包裹
有正索引和负索引
正索引从0 左边
负索引从-1 右边
"""

# 01定义
list_empty= []
list_info = [1, 2, 3, 'hello', True]
#转化字符串为列表
list_info2 = list('hello')
print(list_empty,list_info2,list_info)

#02列表查询相关操作
#获取元素
print(list_info[0])
print(list_info[-1])
print(list_info[0:3])
#获取索引位置
print(list_info.index('hello'))
#判断元素是否存在
print('hello' in list_info)
#获取元素出现的次数
#1在python判断的时候为true 0为false
print(1== True)
print(0== False)
print(list_info.count(1))
#获取列表长度
print(len(list_info))

# 03列表新增相关操作
#添加元素
list_info.append('world')
print(list_info)
#插入元素
list_info.insert(0, 'hello')
print(list_info)
#添加多个元素
list_info.extend([1, 2, 3])
print(list_info)

# 05列表删除相关操作
print("删除操作")
#删除元素（remove只能删除第一个，需要搭配while）
list_info.remove('hello')
print(list_info)
#弹出最后一个
list_info.pop()
print(list_info)
#弹出指定位置
list_info.pop(0)
print(list_info)
#删除指定位置
del list_info[0]
print(list_info)
#清空列表
list_info.clear()
print(list_info)

# 06列表修改操作
print("修改操作")
list_info = [1, 2, 3, 'hello', True]
#修改元素
list_info[0] = 'hello'
print(list_info)