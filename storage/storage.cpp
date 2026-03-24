/*
 * storage.cpp
 *
 *  Created on: 2022¦~10¤ë11¤é
 *      Author: martinlee
 */





#include <storage.h>
#include <pybind11/stl_bind.h>

PYBIND11_MAKE_OPAQUE(std::vector<controller_device *>);
namespace py = pybind11;
PYBIND11_DECLARE_HOLDER_TYPE(controller_device_list,  std::shared_ptr<controller_device_list>, true)
PYBIND11_MODULE(storage, m) {

	py::class_<std::vector<controller_device *>>(m, "controller_device_vector")
	    .def(py::init<>())
		.def("clear", &std::vector<controller_device *>::clear)
	    .def("__len__", [](const std::vector<controller_device *> &v) { return v.size(); }); /* Keep vector alive while iterator is used */

  py::class_<controller_device::device_info>(m, "device_info")
						.def("__repr__",
			                    [](const controller_device::device_info &info) {
			                        return "<storage.device_info::device_info, dev_name: " + info.dev_name +
			                        		                                      ", dev_type : "+ info.dev_type +
																				  ", info_name : "+ info.info_name +
																				  ", req_type : "+ info.req_type + ".>";
			                    });

  py::class_<controller_device, std::shared_ptr<controller_device>>(m, "controller_device")
					.def("get_info", &controller_device::get_info)
					.def("get_dev_name", &controller_device::get_dev_name)
					.def("get_info_name", &controller_device::get_info_name)
					.def("get_dev_type", &controller_device::get_dev_type)
					.def("get_req_type", &controller_device::get_req_type)
					.def("get_errno", &controller_device::get_errno)
					.def("get_errmsg", &controller_device::get_errmsg)
					.def("__repr__",
		                    [](const controller_device &cd) {
	  	  	  	  	  	  	  	std::string dev_name = cd.get_dev_name();
		                        return "<storage.controller_device, dev_name: " + dev_name + ".>";
		                    });

  py::class_<controller_device_list, std::shared_ptr<controller_device_list>>(m, "controller_device_list")
 	            .def(py::init<>())
 				.def("size", &controller_device_list::size)
				.def("push_back", &controller_device_list::push_back)
 				.def("at", &controller_device_list::at)
 				.def("__repr__",
 	                    [](const controller_device_list &cdl) {
 	                        return "<example.controller_device_list, size: " +  std::to_string(cdl.size()) + ".>";
 	                    });


  py::class_<nvme_cmd_out>(m, "nvme_cmd_out")
						 .def(py::init<>())
						 .def_readwrite("result", &nvme_cmd_out::result)
  	  	  	  	  	  	 .def_readwrite("status", &nvme_cmd_out::status)
                         .def_readwrite("status_valid", &nvme_cmd_out::status_valid);

  py::class_<nvme_cmd_in>(m, "nvme_cmd_in")
				.def(py::init<>())
						.def("direction", &nvme_cmd_in::direction)
						.def("set_data_in", [](nvme_cmd_in &m, unsigned char op, py::buffer b, unsigned sz)
											{
	  	  	  	  	  	  	  	  	  	  	  /* Request a buffer descriptor from Python */
	          	  	  	  	  	  	  	  	  	  py::buffer_info info = b.request();
	          	  	  	  	  	  	  	  	  	  m.set_data_in(op,info.ptr, sz);
											})
						.def_readwrite("opcode", &nvme_cmd_in::opcode)
						.def_readwrite("nsid", &nvme_cmd_in::nsid)
						.def_readwrite("cdw10", &nvme_cmd_in::cdw10)
						.def_readwrite("cdw11", &nvme_cmd_in::cdw11)
						.def_readwrite("cdw12", &nvme_cmd_in::cdw12)
						.def_readwrite("cdw13", &nvme_cmd_in::cdw13)
						.def_readwrite("cdw14", &nvme_cmd_in::cdw14)
						.def_readwrite("cdw15", &nvme_cmd_in::cdw15)
						.def_readwrite("buffer", &nvme_cmd_in::buffer)
						.def_readwrite("size", &nvme_cmd_in::size)
  						.def("__repr__",
  			                    [](const controller_device::device_info &info) {
  			                        return "<storage.nvme_cmd_in.>";
  			                    });

  py::class_<nvme_device, std::shared_ptr<nvme_device>, controller_device>(m, "nvme_device")
  				.def("nvme_pass_through", &nvme_device::nvme_pass_through)
				.def("get_nsid", &nvme_device::get_nsid)
  				.def("__repr__",
  	                    [](const nvme_device &nvme_device) {
  	                        return "<storage.nvme_device, nsid: " + std::to_string(nvme_device.get_nsid()) + ".>";
  	                    });

  py::class_<win_controller_device, std::shared_ptr<win_controller_device>, controller_device>(m, "win_controller_device")
			    .def("close", static_cast<bool (win_controller_device::*)()>(&win_controller_device::close))
  				.def("__repr__",
  	                    [](const win10_nvme_device &nvme_device) {
  	                        return "<storage.win_controller_device.>";
  	                    });

  py::class_<win10_nvme_device, std::shared_ptr<win10_nvme_device>, nvme_device, win_controller_device>(m, "win10_nvme_device")
				.def(py::init<controller_interface *, const char *, const char *, unsigned>())
 				.def("nvme_pass_through", &win10_nvme_device::nvme_pass_through)
				.def("open", static_cast<bool (win10_nvme_device::*)()>(&win10_nvme_device::open))

				.def("py_get_nvme_device", [](const win10_nvme_device &nvme_device)
				  						{
				  						 std::cout << nvme_device.get_dev_name()<< std::endl;
				  						})
 				.def("__repr__",
 	                    [](const win10_nvme_device &nvme_device) {
 	                        return "<storage.win10_nvme_device, nsid: " + std::to_string(nvme_device.get_nsid()) + ".>";
 	                    });

  py::class_<controller_interface>(m, "controller_interface")
    				.def("__repr__",
    	                    [](const controller_interface &controller_interface) {
    	                        return "<storage.win_controller_interface.>";
    	                    });

  py::class_<win_controller_interface, controller_interface>(m, "win_controller_interface")
				.def(py::init<>())
				.def("scan_controller_devices", &win_controller_interface::scan_controller_devices)
   				.def("__repr__",
   	                    [](const win_controller_interface &win_controller_interface) {
   	                        return "<storage.win_controller_interface.>";
   	                    });

  py::class_<controller, nvme_controller, win_controller_interface>(m, "controller")
  .def(py::init<>())
  .def("win_scan", &controller::win_scan)
  .def("get_nvme_device", &controller::get_nvme_device)
  .def("__repr__",
          [](const controller &a) {
              return "<storage.controller>";
          })
  ;
}
