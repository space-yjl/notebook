"""
继承: 指子类可以继承父类的属性和方法
与Java不同的是 python的继承可以多继承
继承的结构
class （父类）:
    pass
"""

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def show(self):
        print("我是人父类")
    def only_one(self):
        print("我是父类")
class Student(Person):
    def __init__(self, name, age, score):
        super().__init__(name, age)
        self.score = score
    def show(self):
        return "我是学生子类"

lixiang = Student('张三', 18, 100)
lixiang.only_one()


#多继承

class Team:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def show(self):
        print("我是团队父类")

class niuma(Person, Team):
    def __init__(self, name, age, score):
        super().__init__(name, age)
        self.score = score

    def show(self):
        Team.show(self)


niuma = niuma('张三', 18, 100)
niuma.only_one()
niuma.show()