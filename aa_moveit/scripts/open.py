#!/usr/bin/env python
import sys
import rospy
import moveit_commander
import geometry_msgs.msg

moveit_commander.roscpp_initialize(sys.argv)
rospy.init_node('move_group_python_interface_tutorial', anonymous=True)
robot = moveit_commander.RobotCommander()
scene = moveit_commander.PlanningSceneInterface()
arm_group = moveit_commander.MoveGroupCommander('arm')
hand_group = moveit_commander.MoveGroupCommander('gripper')

arm_group.set_named_target('p1')
plan1 = arm_group.go()

arm_group.set_named_target('p2')
plan1 = arm_group.go()

hand_group.set_named_target('open')
plan1 = hand_group.go()

rospy.sleep(5)
moveit_commander.roscpp_shutdown()


