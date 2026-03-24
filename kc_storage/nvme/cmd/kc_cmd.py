'''

@author: martinlee
'''
import kernel.storage as st
import nvme.nvme_header as nh
import share.dtype as dtype

def identify(dev, buffer):
    if 'nvme' in dev.get_dev_type(): 
        with dev as dev_context:
            nvme_cmd_in = st.nvme_cmd_in()
            opcode = nh.nvme_admin_opcode.identify.value
            nvme_cmd_in.set_data_in(opcode, buffer, 4096)
            nvme_cmd_in.cdw10 = 0x1;
            nvme_cmd_out = st.nvme_cmd_out()
            result = dev_context.nvme_pass_through(nvme_cmd_in, nvme_cmd_out)
            if result is True:
                print(nh.id_ctrl(buffer.tobytes()))
            else:
                raise Exception("Identify failed, " + dev_context.get_errmsg())
    else:
        raise ValueError("It's not nvme device") 
    
def vu_evt_log(dev, offset, buffer, buffer_size):
    if 'nvme' in dev.get_dev_type(): 
        with dev as dev_context:
            nvme_cmd_in = st.nvme_cmd_in()
            opcode = nh.nvme_admin_opcode.vu_evt_log.value
            nvme_cmd_in.set_data_in(opcode, buffer, buffer_size)
            nvme_cmd_in.cdw10 = buffer_size // dtype.dtype_to_bytes.dword.value;
            nvme_cmd_in.cdw12 = offset
            nvme_cmd_out = st.nvme_cmd_out()
            result = dev_context.nvme_pass_through(nvme_cmd_in, nvme_cmd_out)
            if result is False:
                raise Exception("vu_evt_log failed, " + dev_context.get_errmsg()) 
            #   with open('evt_log.bin', 'wb') as f:
            #        buffer.tofile(f)
    else:
        raise ValueError("It's not nvme device") 
    
def vu_overwrite(dev, slba):
    if 'nvme' in dev.get_dev_type(): 
        with dev as dev_context:
            nvme_cmd_in = st.nvme_cmd_in()
            opcode = nh.nvme_admin_opcode.vu_overwrite.value
            nvme_cmd_in.opcode = opcode
            nvme_cmd_in.cdw10 = int(slba) & 0xffffffff;
            nvme_cmd_in.cdw11 = (int(slba) >> 32) & 0xffffffff;
            nvme_cmd_out = st.nvme_cmd_out()
            result = dev_context.nvme_pass_through(nvme_cmd_in, nvme_cmd_out)
            if result is False:
                raise Exception("vu_overwrite failed, " + dev_context.get_errmsg())
    else:
        raise ValueError("It's not nvme device") 