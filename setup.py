from setuptools import find_packages, setup

package_name = 'my_two_wheel_robot'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
    ('share/ament_index/resource_index/packages',
        ['resource/my_two_wheel_robot']),
    ('share/my_two_wheel_robot', ['package.xml']),
    ('share/my_two_wheel_robot/launch', ['launch/display.launch.py']),
    ('share/my_two_wheel_robot/urdf', ['urdf/two_wheel_robot.urdf']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='harini',
    maintainer_email='harini@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
        ],
    },
)
