cmake_minimum_required(VERSION 2.8...3.13)

#set(CMAKE_C_STANDARD  11)
#set(CMAKE_CXX_STANDARD 11)
project (storage_controller)
set(Python_FIND_STRATEGY LOCATION)

# Python 3
set(Python_ROOT "<PATH to 3>" CACHE PATH "..." FORCE)

message("*****************************************")
message("Python_ROOT " ${Python_ROOT})
find_package(Python REQUIRED COMPONENTS Interpreter Development)

message("Python_FOUND " ${Python_FOUND})
message("Python_Interpreter_FOUND " ${Python_Interpreter_FOUND})
message("Python_Development_FOUND " ${Python_Development_FOUND})
   
message("Python_LIBRARIES " ${Python_LIBRARIES})
message("Python_LIBRARY_DIRS " ${Python_LIBRARY_DIRS})
message("Python_INCLUDE_DIRS " ${Python_INCLUDE_DIRS})
message("Python_LINK_OPTIONS " ${Python_LINK_OPTIONS})
message("Python_EXECUTABLE " ${Python_EXECUTABLE})
message("Python_INTERPRETER_ID " ${Python_INTERPRETER_ID})
  
message("Python_VERSION " ${Python_VERSION})
message("Python_VERSION_MAJOR " ${Python_VERSION_MAJOR})
message("Python_VERSION_MINOR " ${Python_VERSION_MINOR})

find_package(pybind11 CONFIG REQUIRED)

message("Pybind11_FOUND " ${Pybind11_FOUND})
message("Pybind11_Interpreter_FOUND " ${Pybind11_Interpreter_FOUND})
message("Pybind11_Development_FOUND " ${Pybind11_Development_FOUND})
   
message("Pybind11_LIBRARIES " ${Pybind11_LIBRARIES})
message("Pybind11_LIBRARY_DIRS " ${Pybind11_LIBRARY_DIRS})
message("Pybind11_INCLUDE_DIRS " ${Pybind11_INCLUDE_DIRS})
message("Pybind11_LINK_OPTIONS " ${Pybind11_LINK_OPTIONS})
message("Pybind11_EXECUTABLE " ${Pybind11_EXECUTABLE})
message("Pybind11_INTERPRETER_ID " ${Pybind11_INTERPRETER_ID})
  
message("Pybind11_VERSION " ${Pybind11_VERSION})
message("Pybind11_VERSION_MAJOR " ${Pybind11_VERSION_MAJOR})
message("Pybind11_VERSION_MINOR " ${Pybind11_VERSION_MINOR})
message("*****************************************")


add_compile_options(
        -Wno-error=maybe-uninitialized -mwindows
       $<$<CONFIG:RELEASE>:-Ofast>
       $<$<CONFIG:DEBUG>:-O0>
       $<$<CONFIG:DEBUG>:-ggdb3>
)

set(SRC_ROOT ${PROJECT_SOURCE_DIR})
set(COMMON_LIB   "")
set(COMMON_INC
	${SRC_ROOT}/ata_controller/inc
    ${SRC_ROOT}/nvme_controller/inc
    ${SRC_ROOT}/scsi_controller/inc
	${SRC_ROOT}/controller/inc
	${SRC_ROOT}/misc/inc
	${SRC_ROOT}/regex/inc
	${SRC_ROOT}/os_win32/inc
	)
	
add_subdirectory(${SRC_ROOT}/misc)
add_subdirectory(${SRC_ROOT}/regex)
add_subdirectory(${SRC_ROOT}/controller)
add_subdirectory(${SRC_ROOT}/nvme_controller)
add_subdirectory(${SRC_ROOT}/ata_controller)
add_subdirectory(${SRC_ROOT}/scsi_controller)
add_subdirectory(${SRC_ROOT}/os_win32)
add_subdirectory(${SRC_ROOT}/storage)

include_directories(${COMMON_INC})

