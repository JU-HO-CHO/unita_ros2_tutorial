import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/jojo/ros2_ws_unita/src/my_package/install/my_package'
