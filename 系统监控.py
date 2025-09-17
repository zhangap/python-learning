import psutil

count = psutil.cpu_count()
print('cpu数量', count)
print('CPU物理核心', psutil.cpu_count(logical=False))


res = psutil.cpu_times()
print('统计CPU的用户／系统／空闲时间：', res)

print('获取内存信息', psutil.virtual_memory())
print('获取磁盘信息', psutil.disk_usage('/'))
