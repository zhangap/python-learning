# 父类
class Animal(object):
    pass


# 哺乳动物
class Mammal(Animal):
    pass

# 鸟类
class Bird(Animal):
    pass


class Runnable(object):
    def run(self):
        print('Running...')


class Flyable(object):
    def fly(self):
        print('flying....')

# 多重继承
class Dog(Mammal, Runnable):
    pass

class Bat(Mammal, Flyable):
    pass