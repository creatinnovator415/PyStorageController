/*
 * controller.cpp
 *
 *  Created on: 2022¦~10¤ë7¤é
 *      Author: martinlee
 */
#include "controller.h"



controller::controller()
:result(0)
{

}


std::shared_ptr<controller_device_list> controller::win_scan(std::string type, std::string  pattern /* = 0*/)
{
	std::shared_ptr<controller_device_list> dev_list_ptr;
	dev_list_ptr = std::make_shared<controller_device_list>();
	this->result = this->scan_controller_devices( *dev_list_ptr,
												  (type.size() == 0) ? NULL : type.data(),
												  (pattern.size() == 0) ? NULL : pattern.data()
												 );
	return dev_list_ptr;
}


