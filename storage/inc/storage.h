/*
 * storage.h
 *
 *  Created on: 2022¦~10¤ë11¤é
 *      Author: martinlee
 */

#ifndef INC_STORAGE_H_
#define INC_STORAGE_H_
#include <pybind11/pybind11.h>
#include <object.h>
#include <controller.h>
class nvme_controller : public controller {
public:
	std::shared_ptr<nvme_device> get_nvme_device(const char * name, const char * type, unsigned nsid)
	override { PYBIND11_OVERRIDE(std::shared_ptr<nvme_device>, controller, get_nvme_device, name, type, nsid); }
};


#endif /* INC_STORAGE_H_ */
