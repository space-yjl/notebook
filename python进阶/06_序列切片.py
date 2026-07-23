#序列切片 基于索引来说的 索引切片
# list[x:y:z] x代表开始索引 y代表结束索引 z代表步长
list_info = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# 正常切片
print(list_info[0:5])
#默认结束索引
print(list_info[0:])
#默认开始索引
print(list_info[:5])
#负索引
print(list_info[-5:])
#步长
print(list_info[::2])
#反转
print(list_info[::-1])