'''

@author: martinlee
'''
import kernel.storage as storage
import nvme.cmd.kc_cmd as kc_cmd

                    
class kc_win10_nvme_device(storage.win10_nvme_device):
    '''
    classdocs
    '''

    def __init__(self, *args, **kwargs):
        '''
        Constructor
        '''
        
        super(kc_win10_nvme_device, self).__init__(*args, **kwargs)
    
    def __enter__(self, *args, **kwargs):
        self.open()
        return self

    def __exit__(self, *args, **kwargs):   
        self.close()
        
    def identify(self, buffer):
        kc_cmd.identify(self, buffer)
        
    def vu_evt_log(self, offset, buffer, buffer_size):
        kc_cmd.vu_evt_log(self, offset, buffer, buffer_size)
        
    def vu_overwrite(self, slba):
        kc_cmd.vu_overwrite(self, slba)    
        
class controller(storage.controller):
    '''
    classdocs
    '''
    dev_list = []
    def __init__(self, *args, **kwargs):
        '''
        Constructor
        '''
        super(controller, self).__init__(*args, **kwargs)
    
    
    def win_scan(self, *args, **kwargs):
        self.dev_list.clear()
        return super(controller, self).win_scan(*args, **kwargs)
    
    def get_nvme_device(self, dev_name, req_type, nsid):

        dev = kc_win10_nvme_device(self, dev_name, req_type, nsid)
        self.dev_list.append(dev)
        return dev 
    
