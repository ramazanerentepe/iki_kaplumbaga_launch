"""
İki kaplumbağa launch dosyası.

kt1 ve kt2 namespace'lerinde birer turtlesim_node ve birer daire_param
düğümü başlatır. Doğrusal hızlar komut satırından verilir:

    ros2 launch launch_py iki_kaplumbaga.launch.py hiz1:=2.0 hiz2:=1.0
"""

import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


def generate_launch_description():
    varsayilan_yaml = os.path.join(
        get_package_share_directory('launch_py'),
        'config',
        'kaplumbaga_params.yaml',
    )

    # 4) Argümanlar
    hiz1_arg = DeclareLaunchArgument(
        'hiz1', default_value='2.0',
        description='kt1 kaplumbağasının doğrusal hızı (m/s)')
    hiz2_arg = DeclareLaunchArgument(
        'hiz2', default_value='1.0',
        description='kt2 kaplumbağasının doğrusal hızı (m/s)')
    yaml_arg = DeclareLaunchArgument(
        'params_file', default_value=varsayilan_yaml,
        description='daire_param parametrelerini içeren YAML dosyası (bonus)')

    hiz1 = LaunchConfiguration('hiz1')
    hiz2 = LaunchConfiguration('hiz2')
    params_file = LaunchConfiguration('params_file')

    # 2) İki simülatör
    sim1 = Node(
        package='turtlesim',
        executable='turtlesim_node',
        namespace='kt1',
        name='sim',
    )
    sim2 = Node(
        package='turtlesim',
        executable='turtlesim_node',
        namespace='kt2',
        name='sim',
    )

    # 3) Hareket düğümleri: her namespace için farklı parametreler.
    # Önce YAML (açısal hız, frekans), sonra komut satırı hızı okunur.
    # value_type=float: "hiz1:=3" yazılsa bile 3.0 (double) olarak gider.
    daire1 = Node(
        package='launch_py',
        executable='daire_param',
        namespace='kt1',
        name='daire_param',
        output='screen',
        parameters=[
            params_file,
            {'dogrusal_hiz': ParameterValue(hiz1, value_type=float)},
        ],
    )
    daire2 = Node(
        package='launch_py',
        executable='daire_param',
        namespace='kt2',
        name='daire_param',
        output='screen',
        parameters=[
            params_file,
            {'dogrusal_hiz': ParameterValue(hiz2, value_type=float)},
        ],
    )

    return LaunchDescription([
        hiz1_arg,
        hiz2_arg,
        yaml_arg,
        sim1,
        sim2,
        daire1,
        daire2,
    ])
