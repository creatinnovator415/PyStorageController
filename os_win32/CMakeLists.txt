include_directories(${COMMON_INC} ./inc)

set(OS_WIN32_SRC ./os_win32.cpp
				 ./wmiquery.cpp)

add_library(_os_win32
			STATIC
    		${OS_WIN32_SRC}
		   )
target_link_libraries(_os_win32 PRIVATE
  _controller
  _misc
  _ata_controller
  _scsi_controller
  _nvme_controller
)      		   
set(COMMON_LIB ${COMMON_LIB} _os_win32)