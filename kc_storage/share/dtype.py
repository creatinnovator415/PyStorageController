'''

@author: martinlee
'''
from enum import Enum


class dtype_to_bytes(Enum):
    byte     = 1
    word     = 2
    dword    = 4
    long     = 8
