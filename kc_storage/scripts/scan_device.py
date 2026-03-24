import sys
import numpy as np
import sys
import os
import kernel.kc as kc 

        
        
controller = kc.controller()
device_list = controller.win_scan("pd","")
device_list_size = device_list.size()
nvme_cmd_in = kc.storage.nvme_cmd_in()
nvme_cmd_in.set_data_in(6, np.zeros(4096, dtype=np.uint8), 4096)
nvme_cmd_out = kc.storage.nvme_cmd_out()

for index in range(device_list_size):
    controller_device = device_list.at(index)
    print("dev_name : {}, info_name : {}, dev_type:{}, req_type:{}.".format(controller_device.get_dev_name(),
                                                                            controller_device.get_info_name(),
                                                                            controller_device.get_dev_type(),
                                                                            controller_device.get_req_type()))
