include_directories(${COMMON_INC} ./inc)
set(CONTROLLER_SRC ./controller_ctrl.cpp
                   ./dev_areca.cpp
                   ./dev_interface.cpp
                   ./dev_tunnelled.cpp
                   ./dev_intelliprop.cpp
                   ./controller.cpp)
              
add_library(_controller
			STATIC
    		${CONTROLLER_SRC}
		   )

target_link_libraries(_controller PRIVATE
  _misc
)     
set(COMMON_LIB _controller)