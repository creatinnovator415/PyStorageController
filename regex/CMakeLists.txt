include_directories(${COMMON_INC} ./inc)
set(REGEX_SRC ./regcomp.c
              ./regex_internal.c 
              ./regex.c 
              ./regexec.c)
              
add_library(_regex
			STATIC
    		${REGEX_SRC}
		   )
		   
set(COMMON_LIB ${COMMON_LIB} _regex)		   