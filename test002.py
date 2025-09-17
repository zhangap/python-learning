# print absolute value of an integer:测试
# a = input('please input a number:');
# a = int(a);
# if a >=10:
#     print(a);
# else:
#     print(-a);




print('''
      I\'m Chinese
      I\'m from China,
      I love China;
      ''');
print(2>1 and 2>3);


a = 'ABC'
b = a
a = 'XYZ'
print(a,b)
s4 = r'''Hello,
Bob!'''
print(s4);

print('包含中文字符串。。。')
print('Hi, %s, you have $%d.' %('Tom', 100))

# 去年成绩
s1 = 72
# 今年成绩
s2 = 85 
percent = (s2-s1)/s2 * 100;
result = '去年成绩是%s,今年成绩是%s,提升了%f' %(72,85, percent)
result2 = '去年成绩是{0},今年成绩是{1},提升了{2:.2f}%' .format(72,85, percent)
print(result);
print(result2)

list1 = [1,2,3,4]
print(list1)
list1.append('5')
print(list1)
list1.insert(1, 'sf')
print(list1)
list1.pop(2)
print(list1);

tuple = ('张无忌', '张三丰')
print(tuple, tuple[0], tuple[1])


age = 4
if age >=18:
    print(f'您的年龄是{age},已经是成年人了')
elif age >=6:
    print(f'您的年龄是{age},是青少年了')
else:
    print('you are a kid!');


height=1.75
weight=70.5
bmi = weight/(height**2)

if bmi > 32:
    print(f'您的体重{weight}公斤,您的身高是{height}米，经过计算，您属于：[严重肥胖]');
elif bmi >28 and bmi <=32:
    print(f'您的体重{weight}公斤,您的身高是{height}米，经过计算，您属于：[肥胖]');
elif bmi > 25 and bmi <=28:
    print(f'您的体重{weight}公斤,您的身高是{height}米，经过计算，您属于：[过重]');
elif bmi > 18.5 and bmi <=25:
    print(f'您的体重{weight}公斤,您的身高是{height}米，经过计算，您属于：[正常]');
else:
   print(f'您的体重{weight}公斤,您的身高是{height}米，经过计算，您属于：[过轻]');


people = ['张三', '李四', '王五', '赵六']
for name in people:
    print(name)

sum = 0
for x in [1,2,3,4,5,6,7,8,9,10]:
    sum +=x
print(sum)

list2 = list(range(10))
print(list2)


sum2 = 0
for x in range(101):
    sum2 +=x
print(sum2)

n = 1
while n <=100:
    if n > 10:
        break
    print(n)
    n +=1
print('END')



sum = 0
n = 99
while n > 0:
    sum = sum + n
    n = n-2
print(f'100以内的奇数之和{sum}')


l = ['Bart', 'Lisa', 'Adam']
for name in l:
    print(f'Hello,{name}')

d = {'zhangsan':100, 'lisi': 99, 'wangwu': 98}

print(d['zhangsan'])
# 不存在的值会报错
# print(d['zhaoliu'])
print(d.get('zhaoliu') == None)


s = {1,2,2,3,4}
print(s)