#!/usr/bin/env python3
# -*- config: utf-8 -*-

'a test module'
__author__ = 'fox'

import sys

def test():
    args = sys.argv
    # print(len(args))
    if len(args) ==1:
        print('hello, world!')
    elif len(args) == 2:
        print(f'Hello, {args[1]}')
    else:
        print('Too many arguments')


if __name__ == '__main__':
    test()