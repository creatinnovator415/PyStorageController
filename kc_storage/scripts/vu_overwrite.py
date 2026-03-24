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
    sector_size = 512
    lba_size = 4096
    aligned = lba_size / sector_size
    slba = 0x100 * aligned
    controller = kc.controller()
    device_list = controller.win_scan("pd","")
    device_list_size = device_list.size()

    for index in range(device_list_size):
        
        controller_device = device_list.at(index)
        
        if 'nvme' in controller_device.get_dev_type():
            try:
                controller_device.vu_overwrite(slba)
            except Exception as e:
                print("err:{}".format(e))