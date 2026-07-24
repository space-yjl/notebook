"""
伪多态:
python是动态类型(鸭子类型),所以python的多态是伪多态,不满足三大特性,也能实现多态

真正的多态三大特性
有继承 有重写 有父类引用指向子类对象
"""

#伪多态例子
class Animal:
    def eat(self):
        print("吃")
        print(self.__class__.__name__)

class Dog:
    def eat(self):
        print("小狗吃饭吃")
        print(self.__class__.__name__)

class Cat:
    def eat(self):
        print("小猫吃饭吃")
        print(self.__class__.__name__)

def func(animal):
    animal.eat()


dog = Dog()
cat = Cat()
func(dog)
func(cat)