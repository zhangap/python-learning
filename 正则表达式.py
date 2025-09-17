import re

testStr = '010-12345'

if re.match(r'^\d{3}-\d{3,8}$', testStr):
    print('OK')
else:
    print('ERROR')

if re.match(r'正则表达式', '表达式'):
    print('OK')
else:
    print('ERROR')

# 切分字符串
testStr2 = 'a b     c'

print(testStr2.split(' '))
# 结果 ['a', 'b', '', '', '', '', 'c']

print(re.split(r'\s+', testStr2))
# 结果：['a', 'b', 'c']


print('-----------分组-----------')

result = re.match(r'(\d{3})-(\d{3,8})$', testStr)
print(result.group(0))
print(result.group(1))
print(result.group(2))

time = '19:05:30'
m = re.match(
    r'^(0[0-9]|1[0-9]|2[0-3]|[0-9])\:(0[0-9]|1[0-9]|2[0-9]|3[0-9]|4[0-9]|5[0-9]|[0-9])\:(0[0-9]|1[0-9]|2[0-9]|3[0-9]|4[0-9]|5[0-9]|[0-9])$',
    time)
print(m.groups())

# 验证邮箱
print('......验证邮箱......')
email_reg = re.compile(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$')
def is_valid_email(addr):
    if email_reg.match(addr):
        return True
    else:
        return False

assert is_valid_email('someone@gmial.com')
assert is_valid_email('bob#example.com')