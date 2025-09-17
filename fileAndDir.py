import os


# 操作文件和目录


currentPath = os.path.abspath('.')
print(currentPath)

# 创建新目录
# newPath = os.path.join(currentPath, 'testDir')
# os.mkdir(newPath)
# 删除一个目录
# os.rmdir(newPath)

# 对文件重命名
os.rename('./test1.xlsx', './test.xlsx')

# 过滤当前目录下的所有目录
files = [x for x in os.listdir('.') if os.path.isdir(x)]
print(files)