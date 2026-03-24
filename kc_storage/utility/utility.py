'''

@author: martinlee
'''

def get_bit(original_int:int, start_bit_pos:int, end_bit_pos:int):
    mask = (1 << ( (end_bit_pos - start_bit_pos) + 1 ) ) - 1 
    return (original_int >>  start_bit_pos) & mask 