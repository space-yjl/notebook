"""
字典类似于hash kv组合
key不可重复
无序 无索引 可嵌套
举例:
dict = {name："",age:""}
student = {
    "01":{name："小明",age:"12"}，
    "02":{name："小王",age:"13"}，
    "03":{name："小张",age:"14"}，
}
"""

#01定义
dict_empty = {}
dict_info = {"name":"小王","age":12}
print(dict_empty,dict_info)

#02 方法
#获取字典长度
print(len(dict_info))
#判断key是否存在
print("name" in dict_info)
#获取字典值
print(dict_info["name"])
#获取字典值,不存在返回none
print(dict_info.get("ages"))
#获取字典所有key
print(dict_info.keys())
#获取字典所有value
print(dict_info.values())

#03 修改
dict_info["name"] = "小王"
print(dict_info)
#04新增
dict_info["aihao"] = "乒乓球"
print(dict_info)