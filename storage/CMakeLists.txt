include_directories(${COMMON_INC} ./inc)
set(STORAGE_SRC ./storage.cpp)
message("${COMMON_LIB}")
pybind11_add_module(storage ${STORAGE_SRC})
set_target_properties(storage PROPERTIES PREFIX "")
set_target_properties(storage PROPERTIES SUFFIX ".pyd")
target_link_libraries(storage PRIVATE
  _ata_controller
  _controller
  _misc
  _nvme_controller
  _os_win32
  _scsi_controller
)              

add_custom_command(TARGET storage POST_BUILD
    COMMAND ${CMAKE_COMMAND} -E copy $<TARGET_FILE:storage> ${SRC_ROOT}/kc_storage/kernel/storage.pyd
    COMMENT "Created ${SRC_ROOT}/kc_storage/kernel/storage.pyd"
)
