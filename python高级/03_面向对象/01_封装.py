"""
封装: 把属性和方法定义到类中,对外提供公共的接口,这就是封装
"""

"""
类: 用来定义对象
属性: 用来描述对象
方法: 用来定义对象行为

创建对象: 类名()
类的格式 class 类名:
调用属性 类名.属性名
调用方法 类名.方法名()
"""

class Person(object):
    name = ""
    age = 0
person = Person()
print( person)


"""
python中的魔法方法
__init__() 初始化方法 创建对象的时候自动调用
__new__() 创建对象方法 创建对象之前自动调用
__del__() 删除对象方法 删除对象的时候自动调用
__str__() 输出对象方法 打印对象的时候自动调用
"""

class Person(object):
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def __str__(self):
        return "姓名: %s, 年龄: %d" % (self.name, self.age)
print(Person("张三", 18))
one = Person("里斯", 18)
print(one.name,one.age)