/*
 * dev_ata_cmd_set.h
 *
 *  Created on: 2022¦~9¤ë30¤é
 *      Author: martinlee
 */

#ifndef INC_DEV_ATA_CMD_SET_H_
#define INC_DEV_ATA_CMD_SET_H_

#include "ata_cmd.h" // smart_command_set

/////////////////////////////////////////////////////////////////////////////
// ata_device_with_command_set

/// Adapter class to implement new ATA pass through old interface.

class ata_device_with_command_set
: public /*implements*/ ata_device
{
public:
  /// ATA pass through mapped to ata_command_interface().
  virtual bool ata_pass_through(const ata_cmd_in & in, ata_cmd_out & out);

protected:
  /// Old ATA interface called by ata_pass_through()
  virtual int ata_command_interface(controller_command_set command, int select, char * data) = 0;

  ata_device_with_command_set()
    : controller_device(never_called) { }
};


#endif /* INC_DEV_ATA_CMD_SET_H_ */
