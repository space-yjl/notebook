# 标识符命名规则
"""
1. 标识符只能包含字母、数字、下划线
2. 标识符不能以数字开头
3. 标识符不能使用关键字
"""

#变量基础数据类型
"""
字符串 str 
浮点 float
布尔 bool
整数 int
=====================
查看数据类型 type（x）
=====================
类型转换
str（x）
float（x）
int（x）
bool（x）
"""
a = "hello world"
print(type(a))

b = 1.1
c = 1.2
print(str(b)+str(c))

#输出函数
"""
print(*args,sep=' ',end='\n')
        *args: 代表可以打印多个内容,用逗号分隔
        sep: 代表打印的多个内容在控制台上用默认空格分隔
        end: 代表所有内容打印完后默认是换行操作        
"""
print("hello world",1.1,1.2,sep=" || ")
