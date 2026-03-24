include_directories(${COMMON_INC} ./inc)
set(SCSI_CONTROLLER_SRC ./scsi_cmd.cpp
						./scsi_ata.cpp)
              
add_library(_scsi_controller
			STATIC
    		${SCSI_CONTROLLER_SRC}
		   )
		   
set(COMMON_LIB ${COMMON_LIB} _scsi_controller)	