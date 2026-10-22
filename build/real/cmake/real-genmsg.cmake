# generated from genmsg/cmake/pkg-genmsg.cmake.em

message(STATUS "real: 7 messages, 0 services")

set(MSG_I_FLAGS "-Ireal:/root/Kvalis/devel/share/real/msg;-Iactionlib_msgs:/opt/ros/noetic/share/actionlib_msgs/cmake/../msg;-Istd_msgs:/opt/ros/noetic/share/std_msgs/cmake/../msg")

# Find all generators
find_package(gencpp REQUIRED)
find_package(geneus REQUIRED)
find_package(genlisp REQUIRED)
find_package(gennodejs REQUIRED)
find_package(genpy REQUIRED)

add_custom_target(real_generate_messages ALL)

# verify that message/service dependencies have not changed since configure



get_filename_component(_filename "/root/Kvalis/devel/share/real/msg/BurtotAction.msg" NAME_WE)
add_custom_target(_real_generate_messages_check_deps_${_filename}
  COMMAND ${CATKIN_ENV} ${PYTHON_EXECUTABLE} ${GENMSG_CHECK_DEPS_SCRIPT} "real" "/root/Kvalis/devel/share/real/msg/BurtotAction.msg" "real/BurtotActionGoal:real/BurtotActionFeedback:real/BurtotFeedback:real/BurtotGoal:real/BurtotResult:actionlib_msgs/GoalID:std_msgs/Header:actionlib_msgs/GoalStatus:real/BurtotActionResult"
)

get_filename_component(_filename "/root/Kvalis/devel/share/real/msg/BurtotActionGoal.msg" NAME_WE)
add_custom_target(_real_generate_messages_check_deps_${_filename}
  COMMAND ${CATKIN_ENV} ${PYTHON_EXECUTABLE} ${GENMSG_CHECK_DEPS_SCRIPT} "real" "/root/Kvalis/devel/share/real/msg/BurtotActionGoal.msg" "real/BurtotGoal:actionlib_msgs/GoalID:std_msgs/Header"
)

get_filename_component(_filename "/root/Kvalis/devel/share/real/msg/BurtotActionResult.msg" NAME_WE)
add_custom_target(_real_generate_messages_check_deps_${_filename}
  COMMAND ${CATKIN_ENV} ${PYTHON_EXECUTABLE} ${GENMSG_CHECK_DEPS_SCRIPT} "real" "/root/Kvalis/devel/share/real/msg/BurtotActionResult.msg" "real/BurtotResult:actionlib_msgs/GoalID:std_msgs/Header:actionlib_msgs/GoalStatus"
)

get_filename_component(_filename "/root/Kvalis/devel/share/real/msg/BurtotActionFeedback.msg" NAME_WE)
add_custom_target(_real_generate_messages_check_deps_${_filename}
  COMMAND ${CATKIN_ENV} ${PYTHON_EXECUTABLE} ${GENMSG_CHECK_DEPS_SCRIPT} "real" "/root/Kvalis/devel/share/real/msg/BurtotActionFeedback.msg" "real/BurtotFeedback:actionlib_msgs/GoalID:std_msgs/Header:actionlib_msgs/GoalStatus"
)

get_filename_component(_filename "/root/Kvalis/devel/share/real/msg/BurtotGoal.msg" NAME_WE)
add_custom_target(_real_generate_messages_check_deps_${_filename}
  COMMAND ${CATKIN_ENV} ${PYTHON_EXECUTABLE} ${GENMSG_CHECK_DEPS_SCRIPT} "real" "/root/Kvalis/devel/share/real/msg/BurtotGoal.msg" ""
)

get_filename_component(_filename "/root/Kvalis/devel/share/real/msg/BurtotResult.msg" NAME_WE)
add_custom_target(_real_generate_messages_check_deps_${_filename}
  COMMAND ${CATKIN_ENV} ${PYTHON_EXECUTABLE} ${GENMSG_CHECK_DEPS_SCRIPT} "real" "/root/Kvalis/devel/share/real/msg/BurtotResult.msg" ""
)

get_filename_component(_filename "/root/Kvalis/devel/share/real/msg/BurtotFeedback.msg" NAME_WE)
add_custom_target(_real_generate_messages_check_deps_${_filename}
  COMMAND ${CATKIN_ENV} ${PYTHON_EXECUTABLE} ${GENMSG_CHECK_DEPS_SCRIPT} "real" "/root/Kvalis/devel/share/real/msg/BurtotFeedback.msg" ""
)

#
#  langs = gencpp;geneus;genlisp;gennodejs;genpy
#

### Section generating for lang: gencpp
### Generating Messages
_generate_msg_cpp(real
  "/root/Kvalis/devel/share/real/msg/BurtotAction.msg"
  "${MSG_I_FLAGS}"
  "/root/Kvalis/devel/share/real/msg/BurtotActionGoal.msg;/root/Kvalis/devel/share/real/msg/BurtotActionFeedback.msg;/root/Kvalis/devel/share/real/msg/BurtotFeedback.msg;/root/Kvalis/devel/share/real/msg/BurtotGoal.msg;/root/Kvalis/devel/share/real/msg/BurtotResult.msg;/opt/ros/noetic/share/actionlib_msgs/cmake/../msg/GoalID.msg;/opt/ros/noetic/share/std_msgs/cmake/../msg/Header.msg;/opt/ros/noetic/share/actionlib_msgs/cmake/../msg/GoalStatus.msg;/root/Kvalis/devel/share/real/msg/BurtotActionResult.msg"
  ${CATKIN_DEVEL_PREFIX}/${gencpp_INSTALL_DIR}/real
)
_generate_msg_cpp(real
  "/root/Kvalis/devel/share/real/msg/BurtotActionGoal.msg"
  "${MSG_I_FLAGS}"
  "/root/Kvalis/devel/share/real/msg/BurtotGoal.msg;/opt/ros/noetic/share/actionlib_msgs/cmake/../msg/GoalID.msg;/opt/ros/noetic/share/std_msgs/cmake/../msg/Header.msg"
  ${CATKIN_DEVEL_PREFIX}/${gencpp_INSTALL_DIR}/real
)
_generate_msg_cpp(real
  "/root/Kvalis/devel/share/real/msg/BurtotActionResult.msg"
  "${MSG_I_FLAGS}"
  "/root/Kvalis/devel/share/real/msg/BurtotResult.msg;/opt/ros/noetic/share/actionlib_msgs/cmake/../msg/GoalID.msg;/opt/ros/noetic/share/std_msgs/cmake/../msg/Header.msg;/opt/ros/noetic/share/actionlib_msgs/cmake/../msg/GoalStatus.msg"
  ${CATKIN_DEVEL_PREFIX}/${gencpp_INSTALL_DIR}/real
)
_generate_msg_cpp(real
  "/root/Kvalis/devel/share/real/msg/BurtotActionFeedback.msg"
  "${MSG_I_FLAGS}"
  "/root/Kvalis/devel/share/real/msg/BurtotFeedback.msg;/opt/ros/noetic/share/actionlib_msgs/cmake/../msg/GoalID.msg;/opt/ros/noetic/share/std_msgs/cmake/../msg/Header.msg;/opt/ros/noetic/share/actionlib_msgs/cmake/../msg/GoalStatus.msg"
  ${CATKIN_DEVEL_PREFIX}/${gencpp_INSTALL_DIR}/real
)
_generate_msg_cpp(real
  "/root/Kvalis/devel/share/real/msg/BurtotGoal.msg"
  "${MSG_I_FLAGS}"
  ""
  ${CATKIN_DEVEL_PREFIX}/${gencpp_INSTALL_DIR}/real
)
_generate_msg_cpp(real
  "/root/Kvalis/devel/share/real/msg/BurtotResult.msg"
  "${MSG_I_FLAGS}"
  ""
  ${CATKIN_DEVEL_PREFIX}/${gencpp_INSTALL_DIR}/real
)
_generate_msg_cpp(real
  "/root/Kvalis/devel/share/real/msg/BurtotFeedback.msg"
  "${MSG_I_FLAGS}"
  ""
  ${CATKIN_DEVEL_PREFIX}/${gencpp_INSTALL_DIR}/real
)

### Generating Services

### Generating Module File
_generate_module_cpp(real
  ${CATKIN_DEVEL_PREFIX}/${gencpp_INSTALL_DIR}/real
  "${ALL_GEN_OUTPUT_FILES_cpp}"
)

add_custom_target(real_generate_messages_cpp
  DEPENDS ${ALL_GEN_OUTPUT_FILES_cpp}
)
add_dependencies(real_generate_messages real_generate_messages_cpp)

# add dependencies to all check dependencies targets
get_filename_component(_filename "/root/Kvalis/devel/share/real/msg/BurtotAction.msg" NAME_WE)
add_dependencies(real_generate_messages_cpp _real_generate_messages_check_deps_${_filename})
get_filename_component(_filename "/root/Kvalis/devel/share/real/msg/BurtotActionGoal.msg" NAME_WE)
add_dependencies(real_generate_messages_cpp _real_generate_messages_check_deps_${_filename})
get_filename_component(_filename "/root/Kvalis/devel/share/real/msg/BurtotActionResult.msg" NAME_WE)
add_dependencies(real_generate_messages_cpp _real_generate_messages_check_deps_${_filename})
get_filename_component(_filename "/root/Kvalis/devel/share/real/msg/BurtotActionFeedback.msg" NAME_WE)
add_dependencies(real_generate_messages_cpp _real_generate_messages_check_deps_${_filename})
get_filename_component(_filename "/root/Kvalis/devel/share/real/msg/BurtotGoal.msg" NAME_WE)
add_dependencies(real_generate_messages_cpp _real_generate_messages_check_deps_${_filename})
get_filename_component(_filename "/root/Kvalis/devel/share/real/msg/BurtotResult.msg" NAME_WE)
add_dependencies(real_generate_messages_cpp _real_generate_messages_check_deps_${_filename})
get_filename_component(_filename "/root/Kvalis/devel/share/real/msg/BurtotFeedback.msg" NAME_WE)
add_dependencies(real_generate_messages_cpp _real_generate_messages_check_deps_${_filename})

# target for backward compatibility
add_custom_target(real_gencpp)
add_dependencies(real_gencpp real_generate_messages_cpp)

# register target for catkin_package(EXPORTED_TARGETS)
list(APPEND ${PROJECT_NAME}_EXPORTED_TARGETS real_generate_messages_cpp)

### Section generating for lang: geneus
### Generating Messages
_generate_msg_eus(real
  "/root/Kvalis/devel/share/real/msg/BurtotAction.msg"
  "${MSG_I_FLAGS}"
  "/root/Kvalis/devel/share/real/msg/BurtotActionGoal.msg;/root/Kvalis/devel/share/real/msg/BurtotActionFeedback.msg;/root/Kvalis/devel/share/real/msg/BurtotFeedback.msg;/root/Kvalis/devel/share/real/msg/BurtotGoal.msg;/root/Kvalis/devel/share/real/msg/BurtotResult.msg;/opt/ros/noetic/share/actionlib_msgs/cmake/../msg/GoalID.msg;/opt/ros/noetic/share/std_msgs/cmake/../msg/Header.msg;/opt/ros/noetic/share/actionlib_msgs/cmake/../msg/GoalStatus.msg;/root/Kvalis/devel/share/real/msg/BurtotActionResult.msg"
  ${CATKIN_DEVEL_PREFIX}/${geneus_INSTALL_DIR}/real
)
_generate_msg_eus(real
  "/root/Kvalis/devel/share/real/msg/BurtotActionGoal.msg"
  "${MSG_I_FLAGS}"
  "/root/Kvalis/devel/share/real/msg/BurtotGoal.msg;/opt/ros/noetic/share/actionlib_msgs/cmake/../msg/GoalID.msg;/opt/ros/noetic/share/std_msgs/cmake/../msg/Header.msg"
  ${CATKIN_DEVEL_PREFIX}/${geneus_INSTALL_DIR}/real
)
_generate_msg_eus(real
  "/root/Kvalis/devel/share/real/msg/BurtotActionResult.msg"
  "${MSG_I_FLAGS}"
  "/root/Kvalis/devel/share/real/msg/BurtotResult.msg;/opt/ros/noetic/share/actionlib_msgs/cmake/../msg/GoalID.msg;/opt/ros/noetic/share/std_msgs/cmake/../msg/Header.msg;/opt/ros/noetic/share/actionlib_msgs/cmake/../msg/GoalStatus.msg"
  ${CATKIN_DEVEL_PREFIX}/${geneus_INSTALL_DIR}/real
)
_generate_msg_eus(real
  "/root/Kvalis/devel/share/real/msg/BurtotActionFeedback.msg"
  "${MSG_I_FLAGS}"
  "/root/Kvalis/devel/share/real/msg/BurtotFeedback.msg;/opt/ros/noetic/share/actionlib_msgs/cmake/../msg/GoalID.msg;/opt/ros/noetic/share/std_msgs/cmake/../msg/Header.msg;/opt/ros/noetic/share/actionlib_msgs/cmake/../msg/GoalStatus.msg"
  ${CATKIN_DEVEL_PREFIX}/${geneus_INSTALL_DIR}/real
)
_generate_msg_eus(real
  "/root/Kvalis/devel/share/real/msg/BurtotGoal.msg"
  "${MSG_I_FLAGS}"
  ""
  ${CATKIN_DEVEL_PREFIX}/${geneus_INSTALL_DIR}/real
)
_generate_msg_eus(real
  "/root/Kvalis/devel/share/real/msg/BurtotResult.msg"
  "${MSG_I_FLAGS}"
  ""
  ${CATKIN_DEVEL_PREFIX}/${geneus_INSTALL_DIR}/real
)
_generate_msg_eus(real
  "/root/Kvalis/devel/share/real/msg/BurtotFeedback.msg"
  "${MSG_I_FLAGS}"
  ""
  ${CATKIN_DEVEL_PREFIX}/${geneus_INSTALL_DIR}/real
)

### Generating Services

### Generating Module File
_generate_module_eus(real
  ${CATKIN_DEVEL_PREFIX}/${geneus_INSTALL_DIR}/real
  "${ALL_GEN_OUTPUT_FILES_eus}"
)

add_custom_target(real_generate_messages_eus
  DEPENDS ${ALL_GEN_OUTPUT_FILES_eus}
)
add_dependencies(real_generate_messages real_generate_messages_eus)

# add dependencies to all check dependencies targets
get_filename_component(_filename "/root/Kvalis/devel/share/real/msg/BurtotAction.msg" NAME_WE)
add_dependencies(real_generate_messages_eus _real_generate_messages_check_deps_${_filename})
get_filename_component(_filename "/root/Kvalis/devel/share/real/msg/BurtotActionGoal.msg" NAME_WE)
add_dependencies(real_generate_messages_eus _real_generate_messages_check_deps_${_filename})
get_filename_component(_filename "/root/Kvalis/devel/share/real/msg/BurtotActionResult.msg" NAME_WE)
add_dependencies(real_generate_messages_eus _real_generate_messages_check_deps_${_filename})
get_filename_component(_filename "/root/Kvalis/devel/share/real/msg/BurtotActionFeedback.msg" NAME_WE)
add_dependencies(real_generate_messages_eus _real_generate_messages_check_deps_${_filename})
get_filename_component(_filename "/root/Kvalis/devel/share/real/msg/BurtotGoal.msg" NAME_WE)
add_dependencies(real_generate_messages_eus _real_generate_messages_check_deps_${_filename})
get_filename_component(_filename "/root/Kvalis/devel/share/real/msg/BurtotResult.msg" NAME_WE)
add_dependencies(real_generate_messages_eus _real_generate_messages_check_deps_${_filename})
get_filename_component(_filename "/root/Kvalis/devel/share/real/msg/BurtotFeedback.msg" NAME_WE)
add_dependencies(real_generate_messages_eus _real_generate_messages_check_deps_${_filename})

# target for backward compatibility
add_custom_target(real_geneus)
add_dependencies(real_geneus real_generate_messages_eus)

# register target for catkin_package(EXPORTED_TARGETS)
list(APPEND ${PROJECT_NAME}_EXPORTED_TARGETS real_generate_messages_eus)

### Section generating for lang: genlisp
### Generating Messages
_generate_msg_lisp(real
  "/root/Kvalis/devel/share/real/msg/BurtotAction.msg"
  "${MSG_I_FLAGS}"
  "/root/Kvalis/devel/share/real/msg/BurtotActionGoal.msg;/root/Kvalis/devel/share/real/msg/BurtotActionFeedback.msg;/root/Kvalis/devel/share/real/msg/BurtotFeedback.msg;/root/Kvalis/devel/share/real/msg/BurtotGoal.msg;/root/Kvalis/devel/share/real/msg/BurtotResult.msg;/opt/ros/noetic/share/actionlib_msgs/cmake/../msg/GoalID.msg;/opt/ros/noetic/share/std_msgs/cmake/../msg/Header.msg;/opt/ros/noetic/share/actionlib_msgs/cmake/../msg/GoalStatus.msg;/root/Kvalis/devel/share/real/msg/BurtotActionResult.msg"
  ${CATKIN_DEVEL_PREFIX}/${genlisp_INSTALL_DIR}/real
)
_generate_msg_lisp(real
  "/root/Kvalis/devel/share/real/msg/BurtotActionGoal.msg"
  "${MSG_I_FLAGS}"
  "/root/Kvalis/devel/share/real/msg/BurtotGoal.msg;/opt/ros/noetic/share/actionlib_msgs/cmake/../msg/GoalID.msg;/opt/ros/noetic/share/std_msgs/cmake/../msg/Header.msg"
  ${CATKIN_DEVEL_PREFIX}/${genlisp_INSTALL_DIR}/real
)
_generate_msg_lisp(real
  "/root/Kvalis/devel/share/real/msg/BurtotActionResult.msg"
  "${MSG_I_FLAGS}"
  "/root/Kvalis/devel/share/real/msg/BurtotResult.msg;/opt/ros/noetic/share/actionlib_msgs/cmake/../msg/GoalID.msg;/opt/ros/noetic/share/std_msgs/cmake/../msg/Header.msg;/opt/ros/noetic/share/actionlib_msgs/cmake/../msg/GoalStatus.msg"
  ${CATKIN_DEVEL_PREFIX}/${genlisp_INSTALL_DIR}/real
)
_generate_msg_lisp(real
  "/root/Kvalis/devel/share/real/msg/BurtotActionFeedback.msg"
  "${MSG_I_FLAGS}"
  "/root/Kvalis/devel/share/real/msg/BurtotFeedback.msg;/opt/ros/noetic/share/actionlib_msgs/cmake/../msg/GoalID.msg;/opt/ros/noetic/share/std_msgs/cmake/../msg/Header.msg;/opt/ros/noetic/share/actionlib_msgs/cmake/../msg/GoalStatus.msg"
  ${CATKIN_DEVEL_PREFIX}/${genlisp_INSTALL_DIR}/real
)
_generate_msg_lisp(real
  "/root/Kvalis/devel/share/real/msg/BurtotGoal.msg"
  "${MSG_I_FLAGS}"
  ""
  ${CATKIN_DEVEL_PREFIX}/${genlisp_INSTALL_DIR}/real
)
_generate_msg_lisp(real
  "/root/Kvalis/devel/share/real/msg/BurtotResult.msg"
  "${MSG_I_FLAGS}"
  ""
  ${CATKIN_DEVEL_PREFIX}/${genlisp_INSTALL_DIR}/real
)
_generate_msg_lisp(real
  "/root/Kvalis/devel/share/real/msg/BurtotFeedback.msg"
  "${MSG_I_FLAGS}"
  ""
  ${CATKIN_DEVEL_PREFIX}/${genlisp_INSTALL_DIR}/real
)

### Generating Services

### Generating Module File
_generate_module_lisp(real
  ${CATKIN_DEVEL_PREFIX}/${genlisp_INSTALL_DIR}/real
  "${ALL_GEN_OUTPUT_FILES_lisp}"
)

add_custom_target(real_generate_messages_lisp
  DEPENDS ${ALL_GEN_OUTPUT_FILES_lisp}
)
add_dependencies(real_generate_messages real_generate_messages_lisp)

# add dependencies to all check dependencies targets
get_filename_component(_filename "/root/Kvalis/devel/share/real/msg/BurtotAction.msg" NAME_WE)
add_dependencies(real_generate_messages_lisp _real_generate_messages_check_deps_${_filename})
get_filename_component(_filename "/root/Kvalis/devel/share/real/msg/BurtotActionGoal.msg" NAME_WE)
add_dependencies(real_generate_messages_lisp _real_generate_messages_check_deps_${_filename})
get_filename_component(_filename "/root/Kvalis/devel/share/real/msg/BurtotActionResult.msg" NAME_WE)
add_dependencies(real_generate_messages_lisp _real_generate_messages_check_deps_${_filename})
get_filename_component(_filename "/root/Kvalis/devel/share/real/msg/BurtotActionFeedback.msg" NAME_WE)
add_dependencies(real_generate_messages_lisp _real_generate_messages_check_deps_${_filename})
get_filename_component(_filename "/root/Kvalis/devel/share/real/msg/BurtotGoal.msg" NAME_WE)
add_dependencies(real_generate_messages_lisp _real_generate_messages_check_deps_${_filename})
get_filename_component(_filename "/root/Kvalis/devel/share/real/msg/BurtotResult.msg" NAME_WE)
add_dependencies(real_generate_messages_lisp _real_generate_messages_check_deps_${_filename})
get_filename_component(_filename "/root/Kvalis/devel/share/real/msg/BurtotFeedback.msg" NAME_WE)
add_dependencies(real_generate_messages_lisp _real_generate_messages_check_deps_${_filename})

# target for backward compatibility
add_custom_target(real_genlisp)
add_dependencies(real_genlisp real_generate_messages_lisp)

# register target for catkin_package(EXPORTED_TARGETS)
list(APPEND ${PROJECT_NAME}_EXPORTED_TARGETS real_generate_messages_lisp)

### Section generating for lang: gennodejs
### Generating Messages
_generate_msg_nodejs(real
  "/root/Kvalis/devel/share/real/msg/BurtotAction.msg"
  "${MSG_I_FLAGS}"
  "/root/Kvalis/devel/share/real/msg/BurtotActionGoal.msg;/root/Kvalis/devel/share/real/msg/BurtotActionFeedback.msg;/root/Kvalis/devel/share/real/msg/BurtotFeedback.msg;/root/Kvalis/devel/share/real/msg/BurtotGoal.msg;/root/Kvalis/devel/share/real/msg/BurtotResult.msg;/opt/ros/noetic/share/actionlib_msgs/cmake/../msg/GoalID.msg;/opt/ros/noetic/share/std_msgs/cmake/../msg/Header.msg;/opt/ros/noetic/share/actionlib_msgs/cmake/../msg/GoalStatus.msg;/root/Kvalis/devel/share/real/msg/BurtotActionResult.msg"
  ${CATKIN_DEVEL_PREFIX}/${gennodejs_INSTALL_DIR}/real
)
_generate_msg_nodejs(real
  "/root/Kvalis/devel/share/real/msg/BurtotActionGoal.msg"
  "${MSG_I_FLAGS}"
  "/root/Kvalis/devel/share/real/msg/BurtotGoal.msg;/opt/ros/noetic/share/actionlib_msgs/cmake/../msg/GoalID.msg;/opt/ros/noetic/share/std_msgs/cmake/../msg/Header.msg"
  ${CATKIN_DEVEL_PREFIX}/${gennodejs_INSTALL_DIR}/real
)
_generate_msg_nodejs(real
  "/root/Kvalis/devel/share/real/msg/BurtotActionResult.msg"
  "${MSG_I_FLAGS}"
  "/root/Kvalis/devel/share/real/msg/BurtotResult.msg;/opt/ros/noetic/share/actionlib_msgs/cmake/../msg/GoalID.msg;/opt/ros/noetic/share/std_msgs/cmake/../msg/Header.msg;/opt/ros/noetic/share/actionlib_msgs/cmake/../msg/GoalStatus.msg"
  ${CATKIN_DEVEL_PREFIX}/${gennodejs_INSTALL_DIR}/real
)
_generate_msg_nodejs(real
  "/root/Kvalis/devel/share/real/msg/BurtotActionFeedback.msg"
  "${MSG_I_FLAGS}"
  "/root/Kvalis/devel/share/real/msg/BurtotFeedback.msg;/opt/ros/noetic/share/actionlib_msgs/cmake/../msg/GoalID.msg;/opt/ros/noetic/share/std_msgs/cmake/../msg/Header.msg;/opt/ros/noetic/share/actionlib_msgs/cmake/../msg/GoalStatus.msg"
  ${CATKIN_DEVEL_PREFIX}/${gennodejs_INSTALL_DIR}/real
)
_generate_msg_nodejs(real
  "/root/Kvalis/devel/share/real/msg/BurtotGoal.msg"
  "${MSG_I_FLAGS}"
  ""
  ${CATKIN_DEVEL_PREFIX}/${gennodejs_INSTALL_DIR}/real
)
_generate_msg_nodejs(real
  "/root/Kvalis/devel/share/real/msg/BurtotResult.msg"
  "${MSG_I_FLAGS}"
  ""
  ${CATKIN_DEVEL_PREFIX}/${gennodejs_INSTALL_DIR}/real
)
_generate_msg_nodejs(real
  "/root/Kvalis/devel/share/real/msg/BurtotFeedback.msg"
  "${MSG_I_FLAGS}"
  ""
  ${CATKIN_DEVEL_PREFIX}/${gennodejs_INSTALL_DIR}/real
)

### Generating Services

### Generating Module File
_generate_module_nodejs(real
  ${CATKIN_DEVEL_PREFIX}/${gennodejs_INSTALL_DIR}/real
  "${ALL_GEN_OUTPUT_FILES_nodejs}"
)

add_custom_target(real_generate_messages_nodejs
  DEPENDS ${ALL_GEN_OUTPUT_FILES_nodejs}
)
add_dependencies(real_generate_messages real_generate_messages_nodejs)

# add dependencies to all check dependencies targets
get_filename_component(_filename "/root/Kvalis/devel/share/real/msg/BurtotAction.msg" NAME_WE)
add_dependencies(real_generate_messages_nodejs _real_generate_messages_check_deps_${_filename})
get_filename_component(_filename "/root/Kvalis/devel/share/real/msg/BurtotActionGoal.msg" NAME_WE)
add_dependencies(real_generate_messages_nodejs _real_generate_messages_check_deps_${_filename})
get_filename_component(_filename "/root/Kvalis/devel/share/real/msg/BurtotActionResult.msg" NAME_WE)
add_dependencies(real_generate_messages_nodejs _real_generate_messages_check_deps_${_filename})
get_filename_component(_filename "/root/Kvalis/devel/share/real/msg/BurtotActionFeedback.msg" NAME_WE)
add_dependencies(real_generate_messages_nodejs _real_generate_messages_check_deps_${_filename})
get_filename_component(_filename "/root/Kvalis/devel/share/real/msg/BurtotGoal.msg" NAME_WE)
add_dependencies(real_generate_messages_nodejs _real_generate_messages_check_deps_${_filename})
get_filename_component(_filename "/root/Kvalis/devel/share/real/msg/BurtotResult.msg" NAME_WE)
add_dependencies(real_generate_messages_nodejs _real_generate_messages_check_deps_${_filename})
get_filename_component(_filename "/root/Kvalis/devel/share/real/msg/BurtotFeedback.msg" NAME_WE)
add_dependencies(real_generate_messages_nodejs _real_generate_messages_check_deps_${_filename})

# target for backward compatibility
add_custom_target(real_gennodejs)
add_dependencies(real_gennodejs real_generate_messages_nodejs)

# register target for catkin_package(EXPORTED_TARGETS)
list(APPEND ${PROJECT_NAME}_EXPORTED_TARGETS real_generate_messages_nodejs)

### Section generating for lang: genpy
### Generating Messages
_generate_msg_py(real
  "/root/Kvalis/devel/share/real/msg/BurtotAction.msg"
  "${MSG_I_FLAGS}"
  "/root/Kvalis/devel/share/real/msg/BurtotActionGoal.msg;/root/Kvalis/devel/share/real/msg/BurtotActionFeedback.msg;/root/Kvalis/devel/share/real/msg/BurtotFeedback.msg;/root/Kvalis/devel/share/real/msg/BurtotGoal.msg;/root/Kvalis/devel/share/real/msg/BurtotResult.msg;/opt/ros/noetic/share/actionlib_msgs/cmake/../msg/GoalID.msg;/opt/ros/noetic/share/std_msgs/cmake/../msg/Header.msg;/opt/ros/noetic/share/actionlib_msgs/cmake/../msg/GoalStatus.msg;/root/Kvalis/devel/share/real/msg/BurtotActionResult.msg"
  ${CATKIN_DEVEL_PREFIX}/${genpy_INSTALL_DIR}/real
)
_generate_msg_py(real
  "/root/Kvalis/devel/share/real/msg/BurtotActionGoal.msg"
  "${MSG_I_FLAGS}"
  "/root/Kvalis/devel/share/real/msg/BurtotGoal.msg;/opt/ros/noetic/share/actionlib_msgs/cmake/../msg/GoalID.msg;/opt/ros/noetic/share/std_msgs/cmake/../msg/Header.msg"
  ${CATKIN_DEVEL_PREFIX}/${genpy_INSTALL_DIR}/real
)
_generate_msg_py(real
  "/root/Kvalis/devel/share/real/msg/BurtotActionResult.msg"
  "${MSG_I_FLAGS}"
  "/root/Kvalis/devel/share/real/msg/BurtotResult.msg;/opt/ros/noetic/share/actionlib_msgs/cmake/../msg/GoalID.msg;/opt/ros/noetic/share/std_msgs/cmake/../msg/Header.msg;/opt/ros/noetic/share/actionlib_msgs/cmake/../msg/GoalStatus.msg"
  ${CATKIN_DEVEL_PREFIX}/${genpy_INSTALL_DIR}/real
)
_generate_msg_py(real
  "/root/Kvalis/devel/share/real/msg/BurtotActionFeedback.msg"
  "${MSG_I_FLAGS}"
  "/root/Kvalis/devel/share/real/msg/BurtotFeedback.msg;/opt/ros/noetic/share/actionlib_msgs/cmake/../msg/GoalID.msg;/opt/ros/noetic/share/std_msgs/cmake/../msg/Header.msg;/opt/ros/noetic/share/actionlib_msgs/cmake/../msg/GoalStatus.msg"
  ${CATKIN_DEVEL_PREFIX}/${genpy_INSTALL_DIR}/real
)
_generate_msg_py(real
  "/root/Kvalis/devel/share/real/msg/BurtotGoal.msg"
  "${MSG_I_FLAGS}"
  ""
  ${CATKIN_DEVEL_PREFIX}/${genpy_INSTALL_DIR}/real
)
_generate_msg_py(real
  "/root/Kvalis/devel/share/real/msg/BurtotResult.msg"
  "${MSG_I_FLAGS}"
  ""
  ${CATKIN_DEVEL_PREFIX}/${genpy_INSTALL_DIR}/real
)
_generate_msg_py(real
  "/root/Kvalis/devel/share/real/msg/BurtotFeedback.msg"
  "${MSG_I_FLAGS}"
  ""
  ${CATKIN_DEVEL_PREFIX}/${genpy_INSTALL_DIR}/real
)

### Generating Services

### Generating Module File
_generate_module_py(real
  ${CATKIN_DEVEL_PREFIX}/${genpy_INSTALL_DIR}/real
  "${ALL_GEN_OUTPUT_FILES_py}"
)

add_custom_target(real_generate_messages_py
  DEPENDS ${ALL_GEN_OUTPUT_FILES_py}
)
add_dependencies(real_generate_messages real_generate_messages_py)

# add dependencies to all check dependencies targets
get_filename_component(_filename "/root/Kvalis/devel/share/real/msg/BurtotAction.msg" NAME_WE)
add_dependencies(real_generate_messages_py _real_generate_messages_check_deps_${_filename})
get_filename_component(_filename "/root/Kvalis/devel/share/real/msg/BurtotActionGoal.msg" NAME_WE)
add_dependencies(real_generate_messages_py _real_generate_messages_check_deps_${_filename})
get_filename_component(_filename "/root/Kvalis/devel/share/real/msg/BurtotActionResult.msg" NAME_WE)
add_dependencies(real_generate_messages_py _real_generate_messages_check_deps_${_filename})
get_filename_component(_filename "/root/Kvalis/devel/share/real/msg/BurtotActionFeedback.msg" NAME_WE)
add_dependencies(real_generate_messages_py _real_generate_messages_check_deps_${_filename})
get_filename_component(_filename "/root/Kvalis/devel/share/real/msg/BurtotGoal.msg" NAME_WE)
add_dependencies(real_generate_messages_py _real_generate_messages_check_deps_${_filename})
get_filename_component(_filename "/root/Kvalis/devel/share/real/msg/BurtotResult.msg" NAME_WE)
add_dependencies(real_generate_messages_py _real_generate_messages_check_deps_${_filename})
get_filename_component(_filename "/root/Kvalis/devel/share/real/msg/BurtotFeedback.msg" NAME_WE)
add_dependencies(real_generate_messages_py _real_generate_messages_check_deps_${_filename})

# target for backward compatibility
add_custom_target(real_genpy)
add_dependencies(real_genpy real_generate_messages_py)

# register target for catkin_package(EXPORTED_TARGETS)
list(APPEND ${PROJECT_NAME}_EXPORTED_TARGETS real_generate_messages_py)



if(gencpp_INSTALL_DIR AND EXISTS ${CATKIN_DEVEL_PREFIX}/${gencpp_INSTALL_DIR}/real)
  # install generated code
  install(
    DIRECTORY ${CATKIN_DEVEL_PREFIX}/${gencpp_INSTALL_DIR}/real
    DESTINATION ${gencpp_INSTALL_DIR}
  )
endif()
if(TARGET actionlib_msgs_generate_messages_cpp)
  add_dependencies(real_generate_messages_cpp actionlib_msgs_generate_messages_cpp)
endif()

if(geneus_INSTALL_DIR AND EXISTS ${CATKIN_DEVEL_PREFIX}/${geneus_INSTALL_DIR}/real)
  # install generated code
  install(
    DIRECTORY ${CATKIN_DEVEL_PREFIX}/${geneus_INSTALL_DIR}/real
    DESTINATION ${geneus_INSTALL_DIR}
  )
endif()
if(TARGET actionlib_msgs_generate_messages_eus)
  add_dependencies(real_generate_messages_eus actionlib_msgs_generate_messages_eus)
endif()

if(genlisp_INSTALL_DIR AND EXISTS ${CATKIN_DEVEL_PREFIX}/${genlisp_INSTALL_DIR}/real)
  # install generated code
  install(
    DIRECTORY ${CATKIN_DEVEL_PREFIX}/${genlisp_INSTALL_DIR}/real
    DESTINATION ${genlisp_INSTALL_DIR}
  )
endif()
if(TARGET actionlib_msgs_generate_messages_lisp)
  add_dependencies(real_generate_messages_lisp actionlib_msgs_generate_messages_lisp)
endif()

if(gennodejs_INSTALL_DIR AND EXISTS ${CATKIN_DEVEL_PREFIX}/${gennodejs_INSTALL_DIR}/real)
  # install generated code
  install(
    DIRECTORY ${CATKIN_DEVEL_PREFIX}/${gennodejs_INSTALL_DIR}/real
    DESTINATION ${gennodejs_INSTALL_DIR}
  )
endif()
if(TARGET actionlib_msgs_generate_messages_nodejs)
  add_dependencies(real_generate_messages_nodejs actionlib_msgs_generate_messages_nodejs)
endif()

if(genpy_INSTALL_DIR AND EXISTS ${CATKIN_DEVEL_PREFIX}/${genpy_INSTALL_DIR}/real)
  install(CODE "execute_process(COMMAND \"/usr/bin/python3\" -m compileall \"${CATKIN_DEVEL_PREFIX}/${genpy_INSTALL_DIR}/real\")")
  # install generated code
  install(
    DIRECTORY ${CATKIN_DEVEL_PREFIX}/${genpy_INSTALL_DIR}/real
    DESTINATION ${genpy_INSTALL_DIR}
  )
endif()
if(TARGET actionlib_msgs_generate_messages_py)
  add_dependencies(real_generate_messages_py actionlib_msgs_generate_messages_py)
endif()
