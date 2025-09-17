import time, threading

# 新线程执行的代码

def loop():
    print('thread %s is running...' % threading.current_thread().name)
    n = 0
    while n < 5:
        n += 1
        print('thread %s >>>%s' % (threading.current_thread().name, n))
        time.sleep(5)
    print('thread %s end' % threading.current_thread().name)


print('主进程 %s is running...' % threading.current_thread().name)
t = threading.Thread(target=loop, name = 'LoopThread')
t.start()
t.join()
print('thread %s end' % threading.current_thread().name)