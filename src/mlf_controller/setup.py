from setuptools import find_packages, setup

package_name = 'mlf_controller'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', ['launch/mlf_system.launch.py']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='deenadayal',
    maintainer_email='24mi005@kpriet.ac.in',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
     'console_scripts': [
         
        'pose_listener = mlf_controller.pose_listener:main',
        'tf_broadcaster = mlf_controller.tf_broadcaster:main',
        'follower_controller = mlf_controller.follower_controller:main',
    ],
},

)
