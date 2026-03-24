/*
 * static_assert.h
 *
 *  Created on: 2022¦~10¤ë3¤é
 *      Author: martinlee
 */

#ifndef INC_STATIC_ASSERT_H_
#define INC_STATIC_ASSERT_H_


#if __cplusplus >= 201103 || _MSVC_LANG >= 201103
#define STATIC_ASSERT(x) static_assert((x), #x)
#elif __STDC_VERSION__ >= 201112
#define STATIC_ASSERT(x) _Static_assert((x), #x)
#elif __GNUC__ >= 4
#define STATIC_ASSERT(x) typedef char static_assertion[(x) ? 1 : -1] \
                         __attribute__((unused))
#else
#define STATIC_ASSERT(x) typedef char static_assertion[(x) ? 1 : -1]
#endif

#endif /* INC_STATIC_ASSERT_H_ */
