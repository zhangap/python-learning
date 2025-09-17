import os, time, random
from multiprocessing import Process, Queue

# print('process (%s) start...' % os.getpid())
#
# pid = os.fork()
#
# if pid == 0:
#     print('I am child process (%s) and my parent is %s.' % (os.getpid(), os.getppid()))
# else:
#     print('I (%s) just created a child process (%s).' % (os.getpid(), pid))



# 写数据进程执行的代码
def write(q):
    print('process to write: %s' % os.getpid())
    for value in ['A', 'B', 'C', 'D']:
        print('写入：put %s to queue...' % value)
        q.put(value)
        # 随机睡眠
        time.sleep(random.random())

def read(q):
    print('process to read: %s' % os.getpid())
    while True:
        value = q.get(True)
        print('读取：get %s from queue...' % value)


if __name__ == '__main__':
    # 父进程创建Queue,并传递给各个子进程
    q = Queue()
    pw = Process(target=write, args=(q,))
    pr = Process(target=read, args=(q,))
    # 启动子进程,pw,写入
    pw.start()
    # 启动子进程, pr, 读取
    pr.start()
    # 等待pw结束
    pw.join()
    # pr进程里是死循环，无法等待期结束，只能强行终止
    pr.terminate()