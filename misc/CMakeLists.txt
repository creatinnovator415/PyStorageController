include_directories(${COMMON_INC} ./inc)
set(MISC_SRC ./utility.cpp
             ./knowndrives.cpp)
              
add_library(_misc
			STATIC
    		${MISC_SRC}
		   )

target_link_libraries(_misc PRIVATE
  _regex
)     	   
set(COMMON_LIB _misc)