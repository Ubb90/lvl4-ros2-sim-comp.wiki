# Timelog

* Virtual reality for robotic control 
* Florent Audonnet
* 2330834A
* Gerardo Aragon Camarasa

## Guidance

* This file contains the time log for your project. It will be submitted along with your final dissertation.
* **YOU MUST KEEP THIS UP TO DATE AND UNDER VERSION CONTROL.**
* This timelog should be filled out honestly, regularly (daily) and accurately. It is for *your* benefit.
* Follow the structure provided, grouping time by weeks.  Quantise time to the half hour.

## Week 1

### 24 Sep 2020

* *0.5 hour* meeting with supervisor
* *1 hour* Comparing hosting and project management platform  
* *1 hour* Setting up project
* *1 hour* Filling up wiki with meeting information

### 26 Sep 2020

* *1 hour* setting up vr on both linux and windows

### 27 Sep 2020

* *0.5 hour* Looking at ways to get position data from vr.
* *0.5 hour* Installing [`PyOpenVR`](https://github.com/cmbruns/pyopenvr)


### 28 Sep 2020

* *1 hour* Started working with pyopenvr to get a basic program working
  
### 29 Sep 2020

* *2 hours* looking through the c++ api documentation for openVR and the python implementation of their methods
* *2 hours* Coding of a basic program with lots of experimentation to understand the api
* *1.5 hours* Adding a python file to calculate total hours spent on the project 
* *0.5 hour* Getting pre-commit hook to work

## Week 2
### 30 Sep 2020

* *1.5 hour* Creating a publisher for Ros2 and moving the data receiver into it

### 1 Oct 2020

* *1 hour* Looking for ROS2 compatible robot to test
* *2 hours* Improving the publisher to better handle inorder connection (see commit)

### 3 Oct 2020

* *0.5 hours* Compiling Library
* *1 hour* Installing and understanding Ignition (Its stupid)
* *1 hour* Understanding and setting up MoveIt 2 (Not done. No documentation for moveit2)
* *1 hour* Trying to get rviz model to show in Gazebo or Ignition
## Week 3

### 6 Oct 2020
* *1 hours* Weekly meeting 


### 8 Oct 2020

* *2 hour* Using [dolly](https://github.com/chapulina/dolly) to understand how to use ignition

## Week 4

### 13 Oct 2020

* *2 hours* Weekly meeting and preparation for it
* *3 hours* Fixing launch file and adding robot state and joint publisher and fixing models paths
* *1 hours* Weekly meeting 

### 15 Oct 2020

* *1.5 hours* Updated model not found. Figuring out how to get JointStateController to modify not only Rviz but Ignition model. Tracked the issue to [Github](https://github.com/ignitionrobotics/ros_ign/pull/67) where implementing tf2messages is only present in the ROS1 branch and not the ROS2. Created an issue on [Github](https://github.com/ignitionrobotics/ros_ign/issues/116)

### 18 Oct 2020

* *4 hours* Working on the pull request. Fixing the cherry picking problem. However it doesn't affect the arm movement in ignition.
* *1.5 hour* Figuring out out to control joint using JointController from ignition or trying to get the JointStateController to do it automatically. No documentation makes life hard.

## Week 5

### 19 Oct 2020

* *2 hours* Trying to get ignition to control joint position with [JointPositionController](https://ignitionrobotics.org/api/gazebo/4.0/classignition_1_1gazebo_1_1systems_1_1JointPositionController.html) or [JointPosition](https://ignitionrobotics.org/api/gazebo/4.0/classignition_1_1gazebo_1_1systems_1_1JointController.html). Using a custom publisher to try and publish data from the JointStatePublisher as hte automatic way does not work or is not ported yet. However JointPosition only work for force or velocity control. So using JointPositionController. However topic used for control involves a number that is not allowed by the ign bridge. 
* *0.5 hour* Setting up presentation for meeting.
  
### 20 Oct 2020

* *1.5 hours* Creating an ignition node to subscribe to joint_states from the bridge and to publish it internally to each joint topic. However discovered a bug that the bridge stops working whenever a (JointStatePublisher is run)[https://github.com/ignitionrobotics/ros_ign/issues/118]
* *1 hours* Weekly meeting 

### 21 Oct 2020

* *0.5 hour* Find a way to ignore the bridge problem by publishing each joint state in ros and passing that to ignition. And then subscribing to this topic and republishing them on the correct topic. 
* *1 hour* Updating the node and the ign_publisher to publish valid data. Spams of topic but it should works. Ignition is acting weird and not moving joint when asked.

### 25 Oct 2020

* *2 hours* Fixing the ign pulisher so that values are posted and joint controlled.
* *2 hours* Trying to figure out why the robot joint doesn't move as intended: In no gravity the robot alternate between 2 position for just one joint changed. Setting the velocity does not work and using force prevent movement

## Week 6

### 27 Oct 2020

* *1 hours* Weekly meeting 

### 31 Oct 2020

* *0.5 hour* Reverting to Gazebo as Ignition is not working. Installing gazebo_ros2_control. And figuring out which branch to use as ros_control made [breaking changes](https://github.com/ros-simulation/gazebo_ros2_control/pull/34)
* *0.5 hour* Reinstalling gazebo as it was not working.
* *1 hour* Trying to figure out why running gazebo from the menu works but calling it from terminal fails.
* *1 hour* Tracking the problem to sourcing VrController pkg.
* *1 hour* Fixing the problem: Having to rebuild all packages as some packages were newer with a clean terminal (no sourced file). However vscode retains all of the variable from the terminal it was launch and opening a new terminal sources those old files. Also reordering the folder structure to comply with the standards

## Week 7

### 2 Nov 2020

* *1.5 hour* Getting the arm to spawn inside gazebo.
### 3 Nov 2020

* *1 hours* Weekly meeting 

### 5 Nov 2020

* *1.5 hour* Figuring out out to register the controller: missing `ros__control` parameter in the config(yaml) file. However pid are not getting registered. Tracked problem to the `default_robot_HW` from `gazebo_ros_control`

### 6 Nov 2020

* *1.0 hour* `gazebo_ros_control` has been updated and fixed the problem(owner pushed changes). Arm can be controlled using a node based of the example. However problem with position getting extremely weird. (-12000) of position decreasing each time a call is issued.
* 
### 7 Nov 2020

* *1.0 hour* Watching IROS video and finding relevant papers.
* *0.5 hour* Installing `webots` and `webots_ros_pkg`
* *1.0 hour* Installing `moveit2` and discovering that with `moveit2` it breaks `gazebo_ros_control` (the `moveit` pkg overwrite those of ros2control): FIXED by sourcing `local_setup.sh` instead of `setup.sh` as the latter was sourcing all file previously sourced too.
* *0.5 hour* Adding more pkg to improve repo structure 

## Week 8

### 10 Nov 2020

* *1 hours* Weekly meeting 

### 14 Nov 2020

* *1.5 hours* Watching ROScon moveitWorld and discovering ros servo
* *1.5 hours* Installing Moveit2 again with latest source. Problem with mongob as a package was added that required it. After multiple hour of compiling/trying to get it working i removed the package and hope to never need it.
* *0.5 hour*  Compilling moveit2
* *1.0 hour* Tracking why moveit fails : Reason having source ros-control.

### 15 Nov 2020

* *1.0 hour* Fixing the repo structure to have more logic in organisation
* *2.0 hours* Fixing Gazebo simulation, Fixing Webots simulation to use UR10 
* *2.0 hours* Trying to get moveit to work on ur10 file. Needed to learn a bit of cmake to link packages.
* *0.5 hour* Using a fake publisher to get it move. However i end up with 2 arm superimposed and a debug message saying im close to a singularity

## Week 12

### 8 Dec 2020

* *2 hours* Getting OpenHMD to work with occulus rift: Only orientation support

### 9 Dec 2020

* *2.5 hours* Updating rviz and switching from the demo of moveit_servo to the demo of move_group that works while the other didn't
* *2 hours* Tried to modify the move_group demo to work with ur10 but failed -> package called moveit_rviz. 
* *1.5 hours* Updating webots_simple_arm to use panda instead. Urdf converted to proto file.  
* *1 hours* Getting a controller for panda and working on getting it to respond to movement  
### 10 Dec 2020

* *3.5 hours* Trying to get moveit to publish the joint trajectory so that it can be used by webots and others.

### 11 Dec 2020

* *0.5 hours* Recompiling moveit2 
* *1.5 hours* Creating a listener to joint_states that updates the motor position in webots. Slight delay and possible problems as it does not listen to the joint trajectory. 
* *1.5 hours* Trying to spawn panda in gazebo

### 12 Dec 2020

* *1 hours* Trying to get gazebo to spawn the model.
* *2 hours* Trying to make the unityROS2 works -> Only compatible with dashing and not compatible with ros_control so not yet. 
* *1 hour* Exploring alternatives but only compatible with ROS1

## Week 13

### 14 Dec 2020

* *2 hours* Working on gazebo to spawn the model. After multiple refactor and not a big idea of what change it spawns and model is visible but with loads of error related to missing model when the file exist and it can find other defined in the same way
* *1 hours* Fixing the stutter of webots when using the direct motor control. Caused by simulation in real-time switching to run solved the problem.
* *2 hours* Understanding moveit2 more and implementing a jointTrajectory follower from code using the moveit trajectory
### 15 Dec 2020

* *0.5 hour* Fixing the import of file in gazebo
* *3.5 hours* Working on `gazebo_ros2_pkg` to make it work with the version of `ros2_control` available in moveit. Changes published to a fork in personal repo.
* *0.5 hour* Updating the simple arm package to use the new control for gazebo -> Problem gazebo publishes joint states -> need to find how to disable it as it is causing problem
### 16 Dec 2020

* *2 hour* Developing a wrapper for the action server to remove duplicated code and make allow parameter.
* *2 hour* Figuring out cmake and ament_cmake to build the library and link it
* *1 hour* Trying to get gazebo to stop publishing joint states -> Remapping the gazebo controller does not help as the problem come from ros_control.
* *0.5 hour* Testing the library with the webots packages
### 17 Dec 2020

* *1 hour* Writing the status report
### 18 Dec 2020

* *1 hour* Installing/ Compiling Unreal Engine

## Week 14

### 22 Dec 2020

* *2 hour* Installing ros2 for unreal, Fixing rosbridge to work with ros-foxy but stuck because of an import error. but the module exist so waiting for official release until i come back to unreal
* *1 hour* Figuring out how to disable the joint_state_publisher from ros_control. It can be done with either :
    - `ros2 service call /joint_state_controller/change_state lifecycle_msgs/srv/ChangeState "{transition: {id: 4}}" `
    - `ros2 lifecycle set /joint_state_controller deactivate`
* *1.5 hour* Figuring out how to automatically update the action server if the parameter is changed. Fixing controller to change parameters. Need to find how to pass parameter without a node defined. 
### 23 Dec 2020

* *1 hour* Disabling JointState publisher by creting a node to subscribe to a the service. Handled parameter for the action server
* *1 hour* Updating Ignition package and check if push have been made to implement control but no implementation exist
* *1 hour* Fixing controller -> Some success arm moves but position do not corresponds to control -> Probably related to wrong PID config. Controll achieved by listening to joint states without the need for a control server

### 26 Dec 2020

* *3 hour* Implementing a pyside graph to show resource usage of selected process
### 27 Dec 2020

* *3.5 hour* Continuation of previous day 

## Week 15
### 28 Dec 2020

* *2 hour* Added Dumping all of the process cpu/ram in csv file. Added the option to start with a list of process selected. Must think about switching to an headless version of the app.
* *1 hour* Getting Ros to work on multiple machine
### 29 Dec 2020

* *1.5 hour* Setting up ros 2 on windows and compiling the project there -> trouble because colcon wants a visual studio command prompt to build c++ and even then can't find some packages -> Resolved by only building simple arm which is just python. Also problem launching ros because the python path is hardcoded and even once changed still had problem until i restarted the computer.
* *1 hour* Improving the vr publisher to publish each device on a topic. Topic discovery work out of the box so topic can be listened to on other machine withouth any problem.
  
## Week 16

### 5 Jan 2021

* *1 hours* Weekly meeting 
* *1.5 hour* Setting up ros on second windows computer. Same problem as before.
* *1 hour* Installing oculus software on second machine. Done in the background.
* *3.5 hour* Fixing moveit controller to work with a subscription to the Vr controller hand topic. Fixing some offset and the directions since the axis where not the same
  
### 7 Jan 2021

* *2 hour* Fixing gpu and hardware acceleration problem after update.

### 9 Jan 2021

* *2 hour* Adding a No gui version of the simulation recorder and converted it to a ros package
* *1.5 hour* Working on a spawner to launch all launch files and automatically close it once the process is done

### 10 Jan 2021

* *3.5 hour* Completing the spawner to close after a message is displayed <- Could be refactor into a class but work as it is
* *1.5 hour* Working on getting the monitor to dump the value after the spawner closes it

## Week 17

### 12 Jan 2021

* *1.5 hours* Weekly call
* *1.5 hour* Successfully dumping value thx to https://stackoverflow.com/a/40281422
* *1 hour* Fixing graph to add missing colormap and add label reordering
* *1.5 hour* Refactoring the run recording as a ros node
* *1 hours* Weekly meeting 

### 13 Jan 2021

* *2 hours* Porting Xavier Weiss' code at: https://github.com/DEUCE1957/Automatic-Waste-Sorting to ros2 

### 14 Jan 2021

* *2.5 hours* Figuring out how to spawn object in webots 
* *1 hours* Fix spawning in gazebo 

### 15 Jan 2021

* *1.5 hours* WIP : Multiple moveit controller

### 16 Jan 2021

* *3 hours* Fixed moveit hand group not working-> https://github.com/erdalpekel/panda_simulation/issues/20#issuecomment-691627697  
    Updated fake joint to handle multiple node name 
* *1 hour* Fixing gazebo simulation, moving some executable to a new package. Fixed webots simulation hanging

### 17 Jan 2021

* *2 hours* Added a way to get the cube position from everywhere using a service
* *2 hours* WIP adding collision object in rviz from the spawned object. Need to adjust height for the table. Need to adjust spawning area for cube

## Week 18

### 19 Jan 2021

* *2 hours* Weekly call
* *2 hours* Finding out how to add get pose from gazebo -> loading a new plugin -> must be child of world called libgazebo_ros_state
* *2 hours* Updating moveit controller to get the pose from the service: Using template to avoid code duplication but problem due to compiler not liking that one of the instance of the template do not have the variable has a member of the class
* *1 hours* Weekly meeting 

### 20 Jan 2021

* *1 hour* Debugging moveit controller template
### 20 Jan 2021

* *2 hour* Debugging moveit controller template. problem was due to wrong variable type <- Discovered by switching to function overload. 
* *0.5 hour* Removing panda and ground model from list. fixing location
## Week 19

### 26 Jan 2021

* *1 hours* Weekly meeting 
* *2 hours* Updating webots spawner to make it compatible with the moveit_controller aka service matching those of gazebo

### 27 Jan 2021

* *2 hours* Refactoring moveit_controller to have a node to handle collision for real time update aka splitting into 2 separate files.
* *1 hours* Adding a publisher for the pose of the objective cube.

### 30 Jan 2021

* *1 hours* Removing publisher as the planning scene already give the information
* *1 hours* Fixing rviz collision as objects where added instead of being moved -> cause by variable not being cleared after each loop. Discovering that the move always fail due to robot being rotated by 180 degree so alway collide.
* *1 hours* Fixing wrong rotation
* *2.5 hours* Setting up pick and place. Couldn't use the ros1 approach as the move, pick, place function have yet to be implemented

### 31 Jan 2021

* *1 hours* Fixing the collision to stop node creation spamming and cleaned up old files

## Week 20

### 2 Feb 2021

* *1 hours* Weekly meeting 
* *4.5 hours* Trying to get the gripper to close without colliding with itself. Solved by removing the cube from the map and adding it once it's been let go
* *1 hours* WIP using parameters set the publishing on or off. 
### 3 Feb 2021

* *1.5 hours* Trying async parameter call but it is still blocking. Switching to a a publisher/subscriber method  
* *1.5 hours* fixing run recording to use new parameters, updating pick and place to print error if not at the right location
## Week 21
### 8 Feb 2021

* *3 hours* Fixing gripper closing yet again by adding sleep to make sure the object is removed. Fixing rviz path crashing due to move_group->move actually redoing a path. switching to execute. 
* *1 hours* Fixing run recording to use a certain number of iteration. Adding a timeout in case of failure
* *1 hours* Updating for gazebo

### 9 Feb 2021
* *1 hour* Weekly meeting
* *0.5 hour* Figuring out why gazebo hand controller do not work -> no controller but no clue how to add more.
* *2 hour* Trying new version of gazebo_ros2_control because apparently is now integrating moveit and gazebo -> header not found even after clean install from moveit -> Reverting to previous working version as even new version of moveit do not work with my current setup.
* *0.5 hour* Figuring out the moveit_controller must be switched to hand_arm move group as this is what the controller is expecting or having two action server monitoring each a move group

### 10 Feb 2021
* *2.5 hour* creating a script to plot the output of the run recording

### 11 Feb 2021
* *0.5 hour* Fixing hand closing in gazebo by creating a second action server
* *0.5 hour* Struggling to figure out the height difference between rviz and gazebo

### Total Hours = 211.5