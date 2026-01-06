from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import ExecuteProcess, TimerAction


def generate_launch_description():

    turtlesim_node = Node(
        package='turtlesim',
        executable='turtlesim_node',
        name='turtlesim'
    )

    # Spawn turtle2 AFTER turtlesim starts
    spawn_turtle2 = TimerAction(
        period=2.0,
        actions=[
            ExecuteProcess(
                cmd=[
                    'ros2', 'service', 'call',
                    '/spawn',
                    'turtlesim/srv/Spawn',
                    "{x: 5.0, y: 5.0, theta: 0.0, name: 'turtle2'}"
                ],
                output='screen'
            )
        ]
    )

    # Spawn turtle3 AFTER turtle2
    spawn_turtle3 = TimerAction(
        period=3.0,
        actions=[
            ExecuteProcess(
                cmd=[
                    'ros2', 'service', 'call',
                    '/spawn',
                    'turtlesim/srv/Spawn',
                    "{x: 7.0, y: 5.0, theta: 0.0, name: 'turtle3'}"
                ],
                output='screen'
            )
        ]
    )

    tf_broadcaster = Node(
        package='mlf_controller',
        executable='tf_broadcaster',
        output='screen'
    )

    follower_controller = Node(
        package='mlf_controller',
        executable='follower_controller',
        output='screen'
    )

    return LaunchDescription([
        turtlesim_node,
        spawn_turtle2,
        spawn_turtle3,
        tf_broadcaster,
        follower_controller
    ])
