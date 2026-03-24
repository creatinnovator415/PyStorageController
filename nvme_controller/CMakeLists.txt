include_directories(${COMMON_INC} ./inc)

set(NVME_CONTROLLER_SRC ./nvme_cmd.cpp)
              
add_library(_nvme_controller
			STATIC
    		${NVME_CONTROLLER_SRC}
		   )
		   
set(COMMON_LIB _nvme_controller)