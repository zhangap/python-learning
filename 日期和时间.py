from datetime import datetime, timedelta

now = datetime.now()
print(now)
print(type(now) == datetime)
# 把datetime转换为timestamp
print(now.timestamp())

t = 1758092081.217782
print('是时间戳转换为时间：',datetime.fromtimestamp(t))


print('把字符串转换为时间')
s = '2015-09-17 14:54:41'
cday = datetime.strptime(s, '%Y-%m-%d %H:%M:%S')
print(cday)
print(type(cday) == datetime)

# 在当前时间往后加两个小时
print(now + timedelta(hours=2))
