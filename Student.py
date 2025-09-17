import types
class Student(object):
    name ='CustomStudent'
    def __init__(self,name, score):
        self.__name = name
        self.__score = score
    def print_score(self):
        print(f'{self.__name}={self.__score}')
    def get_name(self):
        return self.__name
    def get_score(self):
        return self.__score



st1 = Student('zhangsan',98)
st2 = Student('lisi', 99)

st1.print_score()
st2.print_score()
# AttributeError: 'Student' object has no attribute '__name'
# print(st1.__name)

print(st1.name)

def fn():
    pass


print(type(fn) == types.FunctionType)
print(dir(st1))


def readImage(fp):
    if hasattr(fp, 'read'):
        return readData(fp)
    return None


def readData(fp):
    pass

