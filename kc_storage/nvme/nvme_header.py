'''
@author: martinlee
'''
import os
import pycstruct
import utility.utility as ut
from enum import Enum

class nvme_admin_opcode(Enum):
    delete_sq     = 0
    create_sq     = 1
    get_log_page  = 2
    delete_cq     = 4
    create_cq     = 5
    identify      = 6
    abort_cmd     = 8
    set_features  = 9
    get_features  = 10
    async_event   = 12
    ns_mgmt       = 13
    activate_fw   = 16
    download_fw   = 17
    dev_self_test = 20
    ns_attach     = 21
    format_nvm    = 128
    security_send = 129
    security_recv = 130
    vu_evt_log    = 194
    vu_overwrite  = 220

class id_ctrl(pycstruct.Instance):
    '''t
    classdocs
    '''
    
    def __init__(self, data):
        '''
        Constructor
        '''
        os.chdir(os.path.dirname(__file__))
        definitions = pycstruct.parse_file('./share/nvme_cmd.h')
        # Dictionary representation
        super(id_ctrl, self).__init__(definitions['nvme_id_ctrl'], data)

    def __repr__(self):
            
            return f'NVME Identify Controller:\n'\
                   f'\tvid       : {self.vid}\n'\
                   f'\tssvid     : {self.ssvid}\n'\
                   f'\tsn        : {self.sn}\n'\
                   f'\tmn        : {self.mn}\n'\
                   f'\tfr        : {self.fr}\n'\
                   f'\trab       : {self.rab}\n'\
                   f'\tieee      : {self.ieee}\n'\
                   f'\tcmic      : {self.cmic}\n'\
                   f'\t\t[3:3] : {ut.get_bit(self.cmic, 3, 3)}    ANA not supported\n'\
                   f'\t\t[2:2] : {ut.get_bit(self.cmic, 2, 2)}    PCI\n'\
                   f'\t\t[1:1] : {ut.get_bit(self.cmic, 1, 1)}    Single Controller\n'\
                   f'\t\t[0:0] : {ut.get_bit(self.cmic, 0, 0)}    Single Port\n'\
                   f'\tmdts      : {self.mdts}\n'\
                   f'\tcntlid    : {self.cntlid}\n'\
                   f'\tver       : {self.ver}\n'\
                   f'\trtd3r     : {self.rtd3r}\n'\
                   f'\trtd3e     : {self.rtd3e}\n'\
                   f'\toaes      : {self.oaes}\n'\
                   f'\t\t[27:27] : {ut.get_bit(self.oaes, 27, 27)}    Zone Descriptor Changed Notices Not Supported\n'\
                   f'\t\t[14:14] : {ut.get_bit(self.oaes, 14, 14)}    Endurance Group Event Aggregate Log Page Change Notice Not Supported\n'\
                   f'\t\t[13:13] : {ut.get_bit(self.oaes, 13, 13)}    LBA Status Information Notices Not Supported\n'\
                   f'\t\t[12:12] : {ut.get_bit(self.oaes, 12, 12)}    Predictable Latency Event Aggregate Log Change Notices Not Supported\n'\
                   f'\t\t[11:11] : {ut.get_bit(self.oaes, 11, 11)}    Asymmetric Namespace Access Change Notices Not Supported\n'\
                   f'\t\t[9:9] : {ut.get_bit(self.oaes, 9, 9)}    Firmware Activation Notices Not Supported\n'\
                   f'\t\t[8:8] : {ut.get_bit(self.oaes, 8, 8)}    Namespace Attribute Changed Event Not Supported\n'\
                   f'\tctratt    : {self.ctratt}\n'\
                   f'\t\t[9:9] : {ut.get_bit(self.ctratt, 9, 9)}    UUID List Not Supported\n'\
                   f'\t\t[7:7] : {ut.get_bit(self.ctratt, 7, 7)}    Namespace Granularity Not Supported\n'\
                   f'\t\t[5:5] : {ut.get_bit(self.ctratt, 5, 5)}    Predictable Latency Mode Not Supported\n'\
                   f'\t\t[4:4] : {ut.get_bit(self.ctratt, 4, 4)}    Endurance Groups Not Supported\n'\
                   f'\t\t[3:3] : {ut.get_bit(self.ctratt, 3, 3)}    Read Recovery Levels Not Supported\n'\
                   f'\t\t[2:2] : {ut.get_bit(self.ctratt, 2, 2)}    NVM Sets Not Supported\n'\
                   f'\t\t[1:1] : {ut.get_bit(self.ctratt, 1, 1)}    Non-Operational Power State Permissive Not Supported\n'\
                   f'\t\t[0:0] : {ut.get_bit(self.ctratt, 0, 0)}    128-bit Host Identifier Not Supported\n'\
                   f'\trrls      : {self.rrls}\n'\
                   f'\tcntrltype : {self.cntrltype}\n'\
                   f'\t\t[7:2] : {ut.get_bit(self.cntrltype, 2, 7)}    Reserved\n'\
                   f'\t\t[1:0] : {ut.get_bit(self.cntrltype, 0, 1)}    Controller type not reported\n'\
                   f'\tfguid     : {self.fguid}\n'\
                   f'\tcrdt1     : {self.crdt1}\n'\
                   f'\tcrdt2     : {self.crdt2}\n'\
                   f'\tcrdt3     : {self.crdt3}\n'\
                   f'\toacs      : {self.oacs}\n'\
                   f'\t\t[9:9] : {ut.get_bit(self.oacs, 9, 9)}    Get LBA Status Capability Not Supported\n'\
                   f'\t\t[8:8] : {ut.get_bit(self.oacs, 8, 8)}    Doorbell Buffer Config Not Supported\n'\
                   f'\t\t[7:7] : {ut.get_bit(self.oacs, 7, 7)}    Virtualization Management Not Supported\n'\
                   f'\t\t[6:6] : {ut.get_bit(self.oacs, 6, 6)}    NVMe-MI Send and Receive Not Supported\n'\
                   f'\t\t[5:5] : {ut.get_bit(self.oacs, 5, 5)}    Directives Not Supported\n'\
                   f'\t\t[4:4] : {ut.get_bit(self.oacs, 4, 4)}    Device Self-test Supported\n'\
                   f'\t\t[3:3] : {ut.get_bit(self.oacs, 3, 3)}    NS Management and Attachment Not Supported\n'\
                   f'\t\t[2:2] : {ut.get_bit(self.oacs, 2, 2)}    FW Commit and Download Supported\n'\
                   f'\t\t[1:1] : {ut.get_bit(self.oacs, 1, 1)}    Format NVM Supported\n'\
                   f'\t\t[0:0] : {ut.get_bit(self.oacs, 0, 0)}    Security Send and Receive Supported\n'\
                   f'\tacl       : {self.acl}\n'\
                   f'\taerl      : {self.aerl}\n'\
                   f'\tfrmw      : {self.frmw}\n'\
                   f'\t\t[4:4] : {ut.get_bit(self.frmw, 4, 4)}    Firmware Activate Without Reset Supported\n'\
                   f'\t\t[3:1] : {ut.get_bit(self.frmw, 1, 3)}    Number of Firmware Slots\n'\
                   f'\t\t[0:0] : {ut.get_bit(self.frmw, 0, 0)}    Firmware Slot 1 Read/Write\n'\
                   f'\tlpa       : {self.lpa}\n'\
                   f'\t\t[4:4] : {ut.get_bit(self.lpa, 4, 4)}    Persistent Event log Not Supported\n'\
                   f'\t\t[3:3] : {ut.get_bit(self.lpa, 3, 3)}    Telemetry host/controller initiated log page Not Supported\n'\
                   f'\t\t[2:2] : {ut.get_bit(self.lpa, 2, 2)}    Extended data for Get Log Page Not Supported\n'\
                   f'\t\t[1:1] : {ut.get_bit(self.lpa, 1, 1)}    Command Effects Log Page Supported\n'\
                   f'\t\t[0:0] : {ut.get_bit(self.lpa, 0, 0)}    SMART/Health Log Page per NS Supported\n'\
                   f'\telpe      : {self.elpe}\n'\
                   f'\tnpss      : {self.npss}\n'\
                   f'\tavscc     : {self.avscc}\n'\
                   f'\t\t[0:0] : {ut.get_bit(self.avscc, 0, 0)}    Admin Vendor Specific Commands uses NVMe Format\n'\
                   f'\tapsta     : {self.apsta}\n'\
                   f'\t\t[0:0] : {ut.get_bit(self.apsta, 0, 0)}    Autonomous Power State Transitions Supported\n'\
                   f'\twctemp    : {self.wctemp}\n'\
                   f'\tcctemp    : {self.cctemp}\n'\
                   f'\tmtfa      : {self.mtfa}\n'\
                   f'\thmpre     : {self.hmpre}\n'\
                   f'\thmmin     : {self.hmmin}\n'\
                   f'\ttnvmcap   : {self.tnvmcap}\n'\
                   f'\tunvmcap   : {self.unvmcap}\n'\
                   f'\trpmbs     : {self.rpmbs}\n'\
                   f'\t\t[31:24]: {ut.get_bit(self.oacs, 0, 0)}    Access Size\n'\
                   f'\t\t[23:16]: {ut.get_bit(self.oacs, 0, 0)}    Total Size\n'\
                   f'\t\t[5:3] : {ut.get_bit(self.oacs, 0, 0)}    Authentication Method\n'\
                   f'\t\t[2:0] : {ut.get_bit(self.oacs, 0, 0)}    Number of RPMB Units\n'\
                   f'\tedstt     : {self.edstt}\n'\
                   f'\tdsto      : {self.dsto}\n'\
                   f'\tfwug      : {self.fwug}\n'\
                   f'\tkas       : {self.kas}\n'\
                   f'\thctma     : {self.hctma}\n'\
                   f'\t\t[0:0] : {ut.get_bit(self.hctma, 0, 0)}    Host Controlled Thermal Management Supported\n'\
                   f'\tmntmt     : {self.mntmt}\n'\
                   f'\tmxtmt     : {self.mxtmt}\n'\
                   f'\tsanicap   : {self.sanicap}\n'\
                   f'\t\t[31:30] : {ut.get_bit(self.sanicap, 30, 31)}    Additional media modification after sanitize operation completes successfully is not defined\n'\
                   f'\t\t[29:29] : {ut.get_bit(self.sanicap, 29, 29)}    No-Deallocate After Sanitize bit in Sanitize command Supported\n'\
                   f'\t\t[2:2] : {ut.get_bit(self.sanicap, 2, 2)}    Overwrite Sanitize Operation Not Supported\n'\
                   f'\t\t[1:1] : {ut.get_bit(self.sanicap, 1, 1)}    Block Erase Sanitize Operation Supported\n'\
                   f'\t\t[0:0] : {ut.get_bit(self.sanicap, 0, 0)}    Crypto Erase Sanitize Operation Supported\n'\
                   f'\thmminds   : {self.hmminds}\n'\
                   f'\thmmaxd    : {self.hmmaxd}\n'\
                   f'\tnsetidmax : {self.nsetidmax}\n'\
                   f'\tendgidmax : {self.endgidmax}\n'\
                   f'\tanatt     : {self.anatt}\n'\
                   f'\tanacap    : {self.anacap}\n'\
                   f'\t\t[7:7] : {ut.get_bit(self.anacap, 7, 7)}    Non-zero group ID Not Supported\n'\
                   f'\t\t[6:6] : {ut.get_bit(self.anacap, 6, 6)}    Group ID does not change\n'\
                   f'\t\t[4:4] : {ut.get_bit(self.anacap, 4, 4)}    ANA Change state Not Supported\n'\
                   f'\t\t[3:3] : {ut.get_bit(self.anacap, 3, 3)}   ANA Persistent Loss state Not Supported\n'\
                   f'\t\t[2:2] : {ut.get_bit(self.anacap, 2, 2)}    ANA Inaccessible state Not Supported\n'\
                   f'\t\t[1:1] : {ut.get_bit(self.anacap, 1, 1)}    ANA Non-optimized state Not Supported\n'\
                   f'\t\t[0:0] : {ut.get_bit(self.anacap, 0, 0)}    ANA Optimized state Not Supported\n'\
                   f'\tanagrpmax : {self.anagrpmax}\n'\
                   f'\tnanagrpid : {self.nanagrpid}\n'\
                   f'\tpels      : {self.pels}\n'\
                   f'\tsqes      : {self.sqes}\n'\
                   f'\t\t[7:4] : {ut.get_bit(self.sqes, 4, 7)}    Max SQ Entry Size (64)\n'\
                   f'\t\t[3:0] : {ut.get_bit(self.sqes, 0, 3)}    Min SQ Entry Size (64)\n'\
                   f'\tcqes      : {self.cqes}\n'\
                   f'\t\t[7:4] : {ut.get_bit(self.cqes, 4, 7)}    Max CQ Entry Size (16)\n'\
                   f'\t\t[3:0] : {ut.get_bit(self.cqes, 0, 3)}    Min CQ Entry Size (16)\n'\
                   f'\tmaxcmd    : {self.maxcmd}\n'\
                   f'\tnn        : {self.nn}\n'\
                   f'\toncs      : {self.oncs}\n'\
                   f'\t\t[8:8] : {ut.get_bit(self.oncs, 8, 8)}    Copy Not Supported\n'\
                   f'\t\t[7:7] : {ut.get_bit(self.oncs, 7, 7)}    Verify Not Supported\n'\
                   f'\t\t[6:6] : {ut.get_bit(self.oncs, 6, 6)}    Timestamp Supported\n'\
                   f'\t\t[5:5] : {ut.get_bit(self.oncs, 5, 5)}    Reservations Not Supported\n'\
                   f'\t\t[4:4] : {ut.get_bit(self.oncs, 4, 4)}    Save and Select Supported\n'\
                   f'\t\t[3:3] : {ut.get_bit(self.oncs, 3, 3)}    Write Zeroes Supported\n'\
                   f'\t\t[2:2] : {ut.get_bit(self.oncs, 2, 2)}    Data Set Management Supported\n'\
                   f'\t\t[1:1] : {ut.get_bit(self.oncs, 1, 1)}    Write Uncorrectable Supported\n'\
                   f'\t\t[0:0] : {ut.get_bit(self.oncs, 0, 0)}    Compare Supported\n'\
                   f'\tfuses     : {self.fuses}\n'\
                   f'\t\t[0:0] : {ut.get_bit(self.fuses, 0, 0)}    Fused Compare and Write Not Supported\n'\
                   f'\tfna       : {self.fna}\n'\
                   f'\t\t[2:2] : {ut.get_bit(self.fna, 2, 2)}    Crypto Erase Supported as part of Secure Erase\n'\
                   f'\t\t[1:1] : {ut.get_bit(self.fna, 1, 1)}    Crypto Erase Applies to Single Namespace(s)\n'\
                   f'\t\t[0:0] : {ut.get_bit(self.fna, 0, 0)}    Format Applies to Single Namespace(s)\n'\
                   f'\tvwc       : {self.vwc}\n'\
                   f'\t\t[2:1] : {ut.get_bit(self.vwc, 1, 2)}    Support for the NSID field set to FFFFFFFFh is not indicated\n'\
                   f'\t\t[0:0] : {ut.get_bit(self.vwc, 0, 0)}    Volatile Write Cache Present\n'\
                   f'\tawun      : {self.awun}\n'\
                   f'\tawupf     : {self.awupf}\n'\
                   f'\ticsvscc     : {self.icsvscc}\n'\
                   f'\t\t[0:0] : {ut.get_bit(self.icsvscc, 0, 0)}    NVM Vendor Specific Commands uses NVMe Format\n'\
                   f'\tnwpc      : {self.nwpc}\n'\
                   f'\t\t[2:2] : {ut.get_bit(self.nwpc, 2, 2)}    Permanent Write Protect Not Supported\n'\
                   f'\t\t[1:1] : {ut.get_bit(self.nwpc, 1, 1)}    Write Protect Until Power Supply Not Supported\n'\
                   f'\t\t[0:0] : {ut.get_bit(self.nwpc, 0, 0)}    No Write Protect and Write Protect Namespace Not Supported\n'\
                   f'\tacwu      : {self.acwu}\n'\
                   f'\tsgls      : {self.sgls}\n'\
                   f'\t\t[1:0]  : {ut.get_bit(self.sgls, 0, 1)}    Scatter-Gather Lists Not Supported\n'\
                   f'\tmnan      : {self.mnan}\n'\
                   f'\tsubnqn    : {self.subnqn}\n'\
                   f'\tioccsz    : {self.ioccsz}\n'\
                   f'\tiorcsz    : {self.iorcsz}\n'\
                   f'\ticdoff    : {self.icdoff}\n'\
                   f'\tfcatt     : {self.fcatt}\n'\
                   f'\t\t[0:0] : {ut.get_bit(self.fcatt, 0, 0)}    Dynamic Controller Model\n'\
                   f'\tmsdbd     : {self.msdbd}\n'
    def __str__(self):
         return self.__repr__()