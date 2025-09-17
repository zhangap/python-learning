from io import StringIO, BytesIO


# 以下是非常繁琐的一种写法
f = None
try:
    f = open('./斗罗星.txt', 'r')
    print(f.read())
except OSError as e:
    print(e)
finally:
    if f:
        f.close()


# 简单写法

with open('./斗罗星.txt', 'r', encoding='utf-8', errors='ignore') as f:
    print(f.read())



print('内存中读写文件')

ff = StringIO()
ff.write('hello world!!!')
ff.write('\n I Love China!!!')

print(ff.getvalue())

print('内存中读文件')

ff = StringIO('Hello!\nHi!\nGoodbye!')
while True:
    s =  ff.readline()
    if s == '':
        break
    print(s.strip())

print('内存中写二进制')
ff = BytesIO()
ff.write('中文'.encode('utf-8'))
print(ff.getvalue())
ff.close()

print('内存中读二进制')
ff = BytesIO(b'\xe4\xb8\xad\xe6\x96\x87')
print(ff.read().decode('utf-8'))
ff.close()