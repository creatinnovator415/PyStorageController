'''

@author: martinlee
'''

import sys
import numpy as np
import sys
import os
import kernel.kc as kc
import nvme.nvme_header as nh


if __name__ == '__main__':
    buffer_size = 16*1024
    controller = kc.controller()
    device_list = controller.win_scan("pd","")
    device_list_size = device_list.size()

    for index in range(device_list_size):
        
        controller_device = device_list.at(index)
        
        if 'nvme' in controller_device.get_dev_type(): 
            try:
                buffer = np.zeros(buffer_size, dtype=np.uint8)
                controller_device.vu_evt_log(1, buffer, buffer_size)
                print("{}".format(buffer.tobytes()))
                with open('evt_log.bin', 'ab') as f:
                    buffer.tofile(f)
            except Exception as e:
                print("err:{}".format(e))