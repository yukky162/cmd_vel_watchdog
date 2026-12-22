import os
from glob import glob
from setuptools import setup

package_name = 'cmd_vel_watchdog'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob('launch/*.launch.py')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Yukie Higuchi',
    maintainer_email='yukine@example.com',
    description='Safety watchdog and slew-rate limiter for /cmd_vel in ROS 2.',
    license='BSD-3-Clause',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'watchdog = cmd_vel_watchdog.watchdog_node:main',
        ],
    },
)
