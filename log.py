import logging
logging.basicConfig(level=logging.INFO)

def foo(s):
    return 10 / s


def bar(s):
    return foo(s) * 2


def main():
    try:
        bar('0')
    except BaseException as e:
        print('error', e)
        logging.exception(e)


v = '0'
n = int(v)
logging.info('n = %d' % n)
print(10/n)

main()
print('END')
