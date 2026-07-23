"""
字符串是不可变类型
有正索引和负索引
正索引从0 左边
负索引从-1 右边
"""

#列举常用的字符串方法
str_info = 'hello world'

#判断是否存在
print('hello' in str_info)

#获取长度
print(len(str_info))

#获取字符
print(str_info[0])

#获取字符切片
print(str_info[0:5])
print(str_info[:5])
print(str_info[-5:])
print("="*20)

#字符串查找
print(str_info.find('world'))
# 从后面开始查找
print(str_info.rfind('world'))

#字符串替换
print(str_info.replace('hello', 'hi'))
print(str_info.replace('hello', 'hi', 1))

#字符串转换
#小写
print(str_info.lower())
#大写
print(str_info.upper())
#首字母大写
print(str_info.capitalize())
#每个单词首字母大写
print(str_info.title())

#字符串分割（默认空格）
print(str_info.split())
print(str_info.split('o'))

#字符串连接
print('-'.join(['hello', 'world']))



