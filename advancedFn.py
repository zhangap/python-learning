from collections.abc import Iterable
import os
r = [1,2,3,4,5]

print(r[0:3])
print(r[1:3])
print(r[-20:-1])

arr = list(range(100))
print(arr)
print('每5个取一个')
print(arr[0:100:5])

# 迭代

dictParams = {'a':1, 'b':2, 'c': 3, 'd': 4}
for key in dictParams:
    print(f'{key}={dictParams[key]}')

print(dictParams.values())

print(isinstance('abc', Iterable))
print(isinstance([1,2,3], Iterable))
print(isinstance(123, Iterable))

for i, value in enumerate(['a','b','c','d']):
    print(i, value)


# 查找最大值和最小值
def findMinAndMax(arr):
    min=None
    max=None
    for value in arr:
        if min == None:
            min = value
        if max == None:
            max = value
        if min > value:
            min = value
        if max < value:
            max =value
    return min,max

print(findMinAndMax([7]))
print(findMinAndMax([7,1]))
print(findMinAndMax([7,1,3,9,5]))


'''
    列表生成式
'''
l = [x * x  for x in range(1,11)]
print(l)
l2 = [x * x for x in range(1,11) if x % 2 ==0]
print(l2)
l3 = [m +n for m in 'ABC' for n in 'XYZ']
print(l3)


# 列出文件和目录
fileList = [d for d in os.listdir('.')]
print(fileList)

dir = {'x': 'A', 'y': 'B', 'z': 'C'}
for k, v in dir.items():
    print(k, '=', v)

tempList = ['Hello', 'World', 'IBM', 'Apple']
tempList = [s.lower() for s in tempList]
print(tempList)


tempList2 = ['Hello', 'World', 18, 'Apple', None]
tempList2 = [s if not isinstance(s, str) else s.lower()  for s in tempList2 ]
print(tempList2)



def power(x):
    return x * x


result = map(power,[1,2,3,4,5,6,7,8,9])
print(list(result))


# filter函数

def is_odd(n):
    return n % 2 == 0

result2 = filter(is_odd,[1,2,3,4,5,6,7,8,9])
print(list(result2))


# 去掉字符串中开头和结尾的空格
def remove_empty(s):
    return s and s.strip()

result3 = filter(remove_empty, ['A', '', 'B', None, 'C', '  '])
print(list(result3))



# sorted 排序
arr = [36,5,-12,9, -21,-22]

print(sorted(arr))
print(sorted(arr, key=abs))

strArr = ['bob', 'about', 'Zoo', 'Credit']
print(sorted(strArr))
print(sorted(strArr, key = str.lower))
print(sorted(strArr, key = str.lower, reverse=True))


tupleArr = [('Bob', 75), ('Adam', 92), ('Bart', 66), ('Lisa', 88)]

def by_name(t):
    return t[0]

print(sorted(tupleArr, key = by_name))


# 延迟求和函数

def lazy_sum(*args):
    def sum():
        result = 0
        for num in args:
            result += num
        return result
    return sum



tempSum = lazy_sum(1,3,5,7,9)
print(tempSum)
print(tempSum())

# 闭包
def count():
    fns =[]
    for i in range(1,4):
        def f():
            return i * i
        fns.append(f)
    return fns

f1,f2, f3 = count()
print(f1())
print(f2())
print(f3())

# 闭包2
def count2():
    fns = []
    def f(j):
        def g():
            return j * j
        return g
    
    for i in range(1,4):
        fns.append(f(i))
    return fns

print('闭包2。。。。。。。。。。')
f1,f2,f3 = count2()
print(f1())
print(f2())
print(f3())


# 利用闭包返回一个计数器函数，每次调用它返回递增整数

def createCounter():
    x = 0
    def counter():
       nonlocal x
       x = x + 1
       return x
    return counter

counterA = createCounter()
print(counterA(), counterA(), counterA(), counterA())


def now():
    print('2024-06-01')

f = now

f()
print(f.__name__)
