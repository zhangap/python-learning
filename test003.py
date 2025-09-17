import math
import pdb
from fun import my_abs, move, power, calc, person, fact

# 参数类型错误
# print(my_abs('abc'))

print(my_abs(-200))

x,y = move(100,100, 60, math.pi / 6)
print(x,y)


print(power(5))
print(power(5,2))
print(power(5,3))



parms = [1,2,3,4,5]
print(calc(1,2,3,4))
print(calc(*parms))


print(person('Bob', 35, city='beijing'))

exter = {'city': '北京', 'job': 'Engineer'}

print(person('Jack', 40, **exter))



print(fact(1))
pdb.set_trace()
# breakpoint()
print(fact(5))