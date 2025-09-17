
# 嵌套调用时，异常也会被捕获
def foo(s):
    return 10 / int(s)

def bar(s):
    return  foo(s) * 2

def main():
    try:
        bar('10q')
    except ZeroDivisionError as e:
        print('error', e)
    except BaseException as e:
        print('error', e)
    finally:
        print('finally...')


if __name__ == '__main__':
    main()