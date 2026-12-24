from setuptools import find_packages, setup

package_name = 'pomodoro_notifier'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='yohei',
    maintainer_email='youpeyi1110@icloud.com',
    description='Pomodoro timer notifier ROS 2 package',
    license='BSD-3-Clause',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'pomodoro_timer = pomodoro_notifier.timer_node:main',
        ],
    },
)
