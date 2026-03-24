'''

@author: martinlee
'''

import sys
import numpy as np
import sys
import os
import socket
import struct
import kernel.kc as kc
import nvme.nvme_header as nh

if __name__ == '__main__':
    buffer_size = 16*1024
    HOST = '0.0.0.0'
    PORT = 1010

    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.bind((HOST, PORT))
    s.listen(5)
    print('server start at: %s:%s' % (HOST, PORT))
    print('wait for connection...')
    
    controller = kc.controller()
    device_list = controller.win_scan("pd","")
    device_list_size = device_list.size()

    for index in range(device_list_size):
        
        controller_device = device_list.at(index)
        
        if 'nvme' in controller_device.get_dev_type(): 
            try:
                
                buffer = np.zeros(buffer_size, dtype=np.uint8)
                log_offset = 0
                
                while True:
                    
                    conn, addr = s.accept()
                    print('connected by ' + str(addr))
                    
                    while True:
                        
                        controller_device.vu_evt_log(log_offset, buffer, buffer_size)
                                           
                        for buffer_index in range(0,buffer_size,32):
                            timestamp, eventid, vp0, vp1, vp2, vp3, vp4, vp5 = struct.unpack('IIIIIIII', buffer[buffer_index:(buffer_index+32)])
                            
                            data = b'\r'
                            frame = "0x{:X}".format(timestamp).encode('utf-8')
                            id = (0xf9 << 24) + (0xf9 << 16) + ((((eventid >> 20) & 0xf) + 1) << 8) + len(frame[2 : ]) + 2  
                            data += struct.pack(">I", id)
                            data += frame
                            
                            frame = " {}".format(eventid).encode('utf-8')
                            id = (0xf9 << 24) + (0xf9 << 16) + ((((eventid >> 20) & 0xf) + 1) << 8) + len(frame)    
                            data += struct.pack(">I", id)
                            data += frame
                            
                            frame = " {}".format(vp0).encode('utf-8')
                            id = (0xf9 << 24) + (0xf9 << 16) + ((((eventid >> 20) & 0xf) + 1) << 8) + len(frame)    
                            data += struct.pack(">I", id)
                            data += frame
                            
                            frame = " {}".format(vp1).encode('utf-8')
                            id = (0xf9 << 24) + (0xf9 << 16) + ((((eventid >> 20) & 0xf) + 1) << 8) + len(frame)    
                            data += struct.pack(">I", id)
                            data += frame
                            
                            frame = " {}".format(vp2).encode('utf-8')
                            id = (0xf9 << 24) + (0xf9 << 16) + ((((eventid >> 20) & 0xf) + 1) << 8) + len(frame)    
                            data += struct.pack(">I", id)
                            data += frame
                            
                            frame = " {}".format(vp3).encode('utf-8')
                            id = (0xf9 << 24) + (0xf9 << 16) + ((((eventid >> 20) & 0xf) + 1) << 8) + len(frame)    
                            data += struct.pack(">I", id)
                            data += frame
                            
                            frame = " {}".format(vp4).encode('utf-8')
                            id = (0xf9 << 24) + (0xf9 << 16) + ((((eventid >> 20) & 0xf) + 1) << 8) + len(frame)    
                            data += struct.pack(">I", id)
                            data += frame
                            
                            frame = " {}\n".format(vp5).encode('utf-8')
                            id = (0xf9 << 24) + (0xf9 << 16) + ((((eventid >> 20) & 0xf) + 1) << 8) + len(frame)    
                            data += struct.pack(">I", id)
                            data += frame
                            
                           
                            #frame += " {} {} {} {} {} {} {}\n".format( eventid, vp0, vp1, vp2, vp3, vp4, vp5).encode('utf-8')
                            conn.send(data)
                            
                        log_offset = log_offset + 1
                        
            except Exception as e:
                print("err:{}".format(e))
            finally:
                if conn:
                    conn.close()