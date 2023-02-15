#! /usr/bin/env python

import rospy

from sensor_msgs.msg import LaserScan

def clbk_laser(msg):
    regions = {
        'right': min(min(msg.ranges[0:143]), 10),
        'fright': min(min(msg.ranges[144:287]), 10),
        'front': min(min(msg.ranges[288:431]), 10),
        'fleft': min(min(msg.ranges[432:575]), 10),
        'left': min(min(msg.ranges[576:713]), 10),
    }
    rospy.loginfo(regions)

def main():
    rospy.init_node('reading_laser')
    sub = rospy.Subscriber('base_scan', LaserScan, clbk_laser)
    rospy.spin()

if __name__ == '__main__':
    main()