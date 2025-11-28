from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
     return LaunchDescription([
        Node(
            package='pkg1',
            executable='write',
            name='receiver'
        ),
        Node(
            package='pkg1',
            executable='warning',
            name='warning'
        ),
        Node(
            package='pkg1',
            executable='battery',
            name='writer'
        )
     ])
