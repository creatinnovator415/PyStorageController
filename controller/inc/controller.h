/*
 * controller.h
 *
 *  Created on: 2022¦~10¤ë7¤é
 *      Author: martinlee
 */

#ifndef INC_CONTROLLER_H_
#define INC_CONTROLLER_H_

#include <iostream>
#include <memory>
#include "dev_interface.h"
#include <os_win32.h>
/// Base class for all devices
class controller
: public win_controller_interface
{
// Types
public:
	using win_controller_interface::get_nvme_device; // inherited with different access modifier
	controller();
	std::shared_ptr<controller_device_list> win_scan(std::string type, std::string  pattern /* = 0*/);
private :

	 int result;
	 std::shared_ptr<controller_device_list> m_win_ctrl_dev_list;
  /// Device info strings
protected:
  /// Constructor to init interface and device info.
  /// Must be called in implementation classes.

};
#endif
