Line Follower Robot (ROS 2 + Gazebo)

A camera-based line follower built with ROS 2 Humble and Ignition Gazebo. A differential-drive robot uses an onboard camera and OpenCV to locate a line on the ground, then steers along it with a PD controller. The robot and track run in simulation.

Line Follower Robot (ROS 2 + Gazebo)

A camera-based line follower built with ROS 2 Humble and Ignition Gazebo. A differential-drive robot uses an onboard camera and OpenCV to locate a line on the ground, then steers along it with a PD controller. The robot and track run in simulation.

**Features**
-Differential-drive robot described in URDF/Xacro, with a camera sensor plugin
-Line detection by thresholding the camera image and tracking the centroid of the detected line contour
-Recovery routine when the line is lost: stop forward motion, then search by turning in the reverse direction after a set number of frames
-Oval track world for Gazebo testing

**Tech Stack**
-ROS 2 Humble (Python, rclpy)
-Ignition Gazebo (via ros_ign_gazebo)
-OpenCV
-URDF / Xacro

**Key Files**
-line_follower_node.py: main control node. Processes camera frames, computes the line centroid, and publishes velocity commands.
-Launch file: starts Gazebo, spawns the robot, and runs the follower node.
-params.yaml: tunable detection and controller parameters.
-URDF/Xacro model: robot body, differential drive, and camera plugin.
-Gazebo world file: oval line track.

**Prerequisites**
Ubuntu 22.04
ROS 2 Humble
Ignition Gazebo bridge: sudo apt install ros-humble-ros-ign
ros-humble-cv-bridge and python3-opencv

**Installation and Build**
bash
source /opt/ros/humble/setup.bash
git clone https://github.com/<your-username>/<repo-name>.git ~/<workspace>/src/<repo-name>
cd ~/<workspace>
rosdep install --from-paths src --ignore-src -r -y
colcon build --symlink-install
source install/setup.bash
Running the Simulation
bash
source /opt/ros/humble/setup.bash
source ~/<workspace>/install/setup.bash
ros2 launch <package_name> <launch_file>

* Gazebo opens with the oval track, the robot spawns on the line, and the controller starts following it.

**Parameter	Purpose**
threshold	Brightness threshold used to isolate the black line
min_area	Minimum contour area. Smaller contours are ignored as noise
Kp	Proportional gain on the centroid error
Kd	Derivative gain on the rate of change of the error
base_speed	Forward speed on straight sections
EMA smoothing factor	Smooths centroid readings across frames to damp noise
Recovery frame count	Number of frames without a line before recovery begins

**Tuning**

Tune in this order, changing one parameter at a time:

threshold
min_area
Kp
Kd
base_speed

Notes from tuning:

Kp alone is not enough for robust curve following. Adding Kd improves the response to how quickly the centroid moves.
EMA smoothing stabilises noisy centroid readings, especially at junctions.
Recovery must stop forward motion before the robot spins. Driving forward while searching makes it drift further off the line.
Known Limitations
Behaviour at complex junctions and sharp turns is not fully validated.
Junctions with two visible lines can cause the centroid to oscillate. EMA smoothing reduces this but does not fully remove it.

**Troubleshooting**

Gazebo opens but the robot does not spawn. Install the Ignition bridge with sudo apt install ros-humble-ros-ign. This provides ros_ign_gazebo and fixed the spawn issue in our setup.

Build fails with stale package errors. Remove the old build outputs and rebuild:

bash
rm -rf build install log
colcon build --symlink-install
Roadmap
Validate the parameter and control fixes on hardware or on more simulated layouts
Continue PD and EMA tuning based on observed performance
Test complex junctions and sharp turns

Learning resources used during this project: Articulated Robotics, The Construct, and Robotics Back-End (YouTube).
