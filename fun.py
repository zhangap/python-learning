import math
# result = abs(-100)
# print(result)

# TypeError: abs() takes exactly one argument (2 given)
# print(abs(-200,1))

# TypeError: bad operand type for abs(): 'str'
# print(abs('123'))

# print(max(1,3,2,6,5,10,20,9,0))


def my_abs(x):
    if not isinstance(x, (int, float)):
        raise TypeError('参数类型错误')
    if x > 0:
        return x
    else:
        return -x

# result = my_abs(-100)
# print(f'自定义函数my_abs(-100)执行结果:{result}')


def move(x, y, step, angle=0):
    nx = x + step * math.cos(angle)
    ny = y - step * math.sin(angle)
    return nx, ny

# 求一个数的n次方
def power(x,n=2):
    s = 1
    while n > 0 :
        n -=1
        s *=x
    return s


# 定义注册函数
def enroll(name, gender, age=6, city='Beijing'):
    pass

# 定义默认参数要牢记一点：默认参数必须只想不变对象
def add_end(l=None):
    if l is None:
        l = []
    l.append('END')
    return l


# 定义可变参数的函数，参数前面要加上*
def calc(*numbers):
    sum =0
    for n in numbers:
        sum += n * n
    return sum


def person(name, age, **kw):
    print(f'name:{name},age:{age}', 'other', kw)


# 递归函数
def fact(n):
    if n ==1:
        return 1
    return n * fact(n-1)

