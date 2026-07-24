#01函数定义
"""
函数固定模板
def 函数名(参数):
    函数体
    return
"""
def hello():
    print('hello world')

hello()

#02函数局部全局变量
"""
局部变量 方法内的变量
全局变量 外部变量
方法内修改局部变量的方法
加global说明
"""

i= 1
print( i)
def hello2():
    global i
    i = 2
    print(i)
hello2()

#03函数参数
"""
位置传参:形参实参位置一致
关键字传参:实参形参个数必须一致
默认参数:定义参数时，提前设置好默认值
可变参数:    *args: 以元组的形式接收位置参数
            **kwargs: 以字典的形式接收关键字参数
"""

def function(name,age, sex):
    print(name,age,sex)

def function2(name,age=18, sex='man'):
    print(name,age,sex)

def function3(**kwargs):
    print(kwargs,type(kwargs))

def function4(*args):
    print(args,type(args))

#位置传参
function('小蜜瓜',18,'man')
#关键字传参
function(name='小蜜瓜',age=18,sex='man')
#默认参数
function2('小蜜瓜')
#可变参数
function3(**{"name":"小蜜瓜","age":18,"sex":"man"})
function3(name = "小蜜瓜",age = 18,sex = "man")
function4("小蜜瓜",18,"man")