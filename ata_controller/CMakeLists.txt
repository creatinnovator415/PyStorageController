include_directories(${COMMON_INC} ./inc)
set(ATA_CONTROLLER_SRC ./ata_cmd.cpp
                       ./dev_ata_cmd_set.cpp)
              
add_library(_ata_controller
			STATIC
    		${ATA_CONTROLLER_SRC}
		   )
		   
target_link_libraries(_ata_controller PRIVATE
  _controller
  _misc
)  
set(COMMON_LIB _ata_controller)