import platform
import sys

from launch import LaunchDescription
from launch_ros.actions import Node

# macOS SIP strips DYLD_LIBRARY_PATH through /usr/bin/env, so run the Python
# nodes with the pixi interpreter directly instead of via their shebang.
PY_PREFIX = sys.executable if platform.system() == 'Darwin' else None

def generate_launch_description():

    # bridge services
    gz_services_bridge = Node(
        package='ros_gz_bridge',
        executable='parameter_bridge',
        name='entity_services_bridge',
        arguments=[
            '/world/pushback/remove@ros_gz_interfaces/srv/DeleteEntity',
            '/world/pushback/create@ros_gz_interfaces/srv/SpawnEntity',
            '/world/pushback/set_pose@ros_gz_interfaces/srv/SetEntityPose'
        ],
        parameters=[{'use_sim_time': True}],
        output='screen'
    ) 

    # robot model bridges
    otto_pose_bridge = Node(
        package='ros_gz_bridge',
        executable='parameter_bridge',
        name='otto_bridge',
        arguments=['model/Otto/pose@geometry_msgs/msg/PoseArray@gz.msgs.Pose_V'], 
        remappings=[('/model/Otto/pose', '/otto_pose')]
    )

    # pose bridge
    object_poses = Node(
        package='pushback_sim',
        executable='pose_bridge.py',
        prefix=PY_PREFIX,
        # output='screen'
    )

    # field locations
    locator = Node(
        package='pushback_sim',
        executable='field_location.py',
        prefix=PY_PREFIX,
        #output='screen'
    )

    # world services endpoint
    world_services = Node(
        package='pushback_sim',
        executable='world_services.py',
        prefix=PY_PREFIX,
        #output='screen'
    )

    # scoring the game
    scoring = Node(
        package='pushback_sim',
        executable='scoring.py',
        prefix=PY_PREFIX,
        output='screen'
    )

    return LaunchDescription([
        otto_pose_bridge,
        object_poses,
        gz_services_bridge,
        scoring,
        world_services,
        locator
    ])
