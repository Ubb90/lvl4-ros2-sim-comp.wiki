# Timelog

- Virtual reality for robotic control
- Florent Audonnet
- 2330834A
- Gerardo Aragon Camarasa

## Guidance

- This file contains the time log for your project. It will be submitted along with your final dissertation.
- **YOU MUST KEEP THIS UP TO DATE AND UNDER VERSION CONTROL.**
- This timelog should be filled out honestly, regularly (daily) and accurately. It is for _your_ benefit.
- Follow the structure provided, grouping time by weeks. Quantise time to the half hour.

## Week 1

### 24 Sep 2020

- _0.5 hour_ meeting with supervisor
- _1 hour_ Comparing hosting and project management platform
- _1 hour_ Setting up project
- _1 hour_ Filling up wiki with meeting information

### 26 Sep 2020

- _1 hour_ setting up vr on both linux and windows

### 27 Sep 2020

- _0.5 hour_ Looking at ways to get position data from vr.
- _0.5 hour_ Installing [`PyOpenVR`](https://github.com/cmbruns/pyopenvr)

### 28 Sep 2020

- _1 hour_ Started working with pyopenvr to get a basic program working

### 29 Sep 2020

- _2 hours_ looking through the c++ api documentation for openVR and the python implementation of their methods
- _2 hours_ Coding of a basic program with lots of experimentation to understand the api
- _1.5 hours_ Adding a python file to calculate total hours spent on the project
- _0.5 hour_ Getting pre-commit hook to work

## Week 2

### 30 Sep 2020

- _1.5 hour_ Creating a publisher for Ros2 and moving the data receiver into it

### 1 Oct 2020

- _1 hour_ Looking for ROS2 compatible robot to test
- _2 hours_ Improving the publisher to better handle different order of controllers (see commit)

### 3 Oct 2020

- _0.5 hours_ Compiling Library
- _1 hour_ Installing and understanding Ignition (Its stupid)
- _1 hour_ Understanding and setting up MoveIt 2 (Not done. No documentation for moveit2)
- _1 hour_ Trying to get rviz model to show in Gazebo or Ignition

## Week 3

### 6 Oct 2020

- _1 hours_ Weekly meeting

### 8 Oct 2020

- _2 hour_ Using [dolly](https://github.com/chapulina/dolly) to understand how to use ignition

## Week 4

### 13 Oct 2020

- _2 hours_ Weekly meeting and preparation for it
- _3 hours_ Fixing launch file and adding robot state and joint publisher and fixing models paths
- _1 hours_ Weekly meeting

### 15 Oct 2020

- _1.5 hours_ Updated model not found. Figuring out how to get JointStateController to modify not only Rviz but Ignition model. Tracked the issue to [Github](https://github.com/ignitionrobotics/ros_ign/pull/67) where implementing tf2messages is only present in the ROS1 branch and not the ROS2. Created an issue on [Github](https://github.com/ignitionrobotics/ros_ign/issues/116)

### 18 Oct 2020

- _4 hours_ Working on the pull request. Fixing the cherry picking problem. However it doesn't affect the arm movement in ignition.
- _1.5 hour_ Figuring out out to control joint using JointController from ignition or trying to get the JointStateController to do it automatically. No documentation makes life hard.

## Week 5

### 19 Oct 2020

- _2 hours_ Trying to get ignition to control joint position with [JointPositionController](https://ignitionrobotics.org/api/gazebo/4.0/classignition_1_1gazebo_1_1systems_1_1JointPositionController.html) or [JointPosition](https://ignitionrobotics.org/api/gazebo/4.0/classignition_1_1gazebo_1_1systems_1_1JointController.html). Using a custom publisher to try and publish data from the JointStatePublisher as hte automatic way does not work or is not ported yet. However JointPosition only work for force or velocity control. So using JointPositionController. However topic used for control involves a number that is not allowed by the ign bridge.
- _0.5 hour_ Setting up presentation for meeting.

### 20 Oct 2020

- _1.5 hours_ Creating an ignition node to subscribe to joint_states from the bridge and to publish it internally to each joint topic. However discovered a bug that the bridge stops working whenever a [JointStatePublisher is run](https://github.com/ignitionrobotics/ros_ign/issues/118)
- _1 hours_ Weekly meeting

### 21 Oct 2020

- _0.5 hour_ Find a way to ignore the bridge problem by publishing each joint state in ros and passing that to ignition. And then subscribing to this topic and republishing them on the correct topic.
- _1 hour_ Updating the node and the ign_publisher to publish valid data. Spams of topic but it should works. Ignition is acting weird and not moving joint when asked.

### 25 Oct 2020

- _2 hours_ Fixing the ign publisher so that values are posted and joint controlled.
- _2 hours_ Trying to figure out why the robot joint doesn't move as intended: In no gravity the robot alternate between 2 position for just one joint changed. Setting the velocity does not work and using force prevent movement

## Week 6

### 27 Oct 2020

- _1 hours_ Weekly meeting

### 31 Oct 2020

- _0.5 hour_ Reverting to Gazebo as Ignition is not working. Installing gazebo_ros2_control. And figuring out which branch to use as ros_control made [breaking changes](https://github.com/ros-simulation/gazebo_ros2_control/pull/34)
- _0.5 hour_ Reinstalling gazebo as it was not working.
- _1 hour_ Trying to figure out why running gazebo from the menu works but calling it from terminal fails.
- _1 hour_ Tracking the problem to sourcing VrController pkg.
- _1 hour_ Fixing the problem: Having to rebuild all packages as some packages were newer with a clean terminal (no sourced file). However vscode retains all of the variable from the terminal it was launch and opening a new terminal sources those old files. Also reordering the folder structure to comply with the standards

## Week 7

### 2 Nov 2020

- _1.5 hour_ Getting the arm to spawn inside gazebo.

### 3 Nov 2020

- _1 hours_ Weekly meeting

### 5 Nov 2020

- _1.5 hour_ Figuring out out to register the controller: missing `ros__control` parameter in the config(yaml) file. However pid are not getting registered. Tracked problem to the `default_robot_HW` from `gazebo_ros_control`

### 6 Nov 2020

- _1.0 hour_ `gazebo_ros_control` has been updated and fixed the problem(owner pushed changes). Arm can be controlled using a node based of the example. However problem with position getting extremely weird. (-12000) of position decreasing each time a call is issued.

### 7 Nov 2020

- _1.0 hour_ Watching IROS video and finding relevant papers.
- _0.5 hour_ Installing `webots` and `webots_ros_pkg`
- _1.0 hour_ Installing `moveit2` and discovering that with `moveit2` it breaks `gazebo_ros_control` (the `moveit` pkg overwrite those of ros2control): FIXED by sourcing `local_setup.sh` instead of `setup.sh` as the latter was sourcing all file previously sourced too.
- _0.5 hour_ Adding more pkg to improve repo structure

## Week 8

### 10 Nov 2020

- _1 hours_ Weekly meeting

### 14 Nov 2020

- _1.5 hours_ Watching ROScon moveitWorld and discovering ros servo
- _1.5 hours_ Installing Moveit2 again with latest source. Problem with mongob as a package was added that required it. After multiple hour of compiling/trying to get it working i removed the package and hope to never need it.
- _0.5 hour_ Compiling moveit2
- _1.0 hour_ Tracking why moveit fails : Reason having source ros-control.

### 15 Nov 2020

- _1.0 hour_ Fixing the repo structure to have more logic in organization
- _2.0 hours_ Fixing Gazebo simulation, Fixing Webots simulation to use UR10
- _2.0 hours_ Trying to get moveit to work on ur10 file. Needed to learn a bit of cmake to link packages.
- _0.5 hour_ Using a fake publisher to get it move. However i end up with 2 arm superimposed and a debug message saying im close to a singularity

## Week 12

### 8 Dec 2020

- _2 hours_ Getting OpenHMD to work with oculus rift: Only orientation support

### 9 Dec 2020

- _2.5 hours_ Updating rviz and switching from the demo of moveit_servo to the demo of move_group that works while the other didn't
- _2 hours_ Tried to modify the move_group demo to work with ur10 but failed -> package called moveit_rviz.
- _1.5 hours_ Updating webots_simple_arm to use panda instead. Urdf converted to proto file.
- _1 hours_ Getting a controller for panda and working on getting it to respond to movement

### 10 Dec 2020

- _3.5 hours_ Trying to get moveit to publish the joint trajectory so that it can be used by webots and others.

### 11 Dec 2020

- _0.5 hours_ Recompiling moveit2
- _1.5 hours_ Creating a listener to joint_states that updates the motor position in webots. Slight delay and possible problems as it does not listen to the joint trajectory.
- _1.5 hours_ Trying to spawn panda in gazebo

### 12 Dec 2020

- _1 hours_ Trying to get gazebo to spawn the model.
- _2 hours_ Trying to make the unityROS2 works -> Only compatible with dashing and not compatible with ros_control so not yet.
- _1 hour_ Exploring alternatives but only compatible with ROS1

## Week 13

### 14 Dec 2020

- _2 hours_ Working on gazebo to spawn the model. After multiple refactor and not a big idea of what change it spawns and model is visible but with loads of error related to missing model when the file exist and it can find other defined in the same way
- _1 hours_ Fixing the stutter of webots when using the direct motor control. Caused by simulation in real-time switching to run solved the problem.
- _2 hours_ Understanding moveit2 more and implementing a jointTrajectory follower from code using the moveit trajectory

### 15 Dec 2020

- _0.5 hour_ Fixing the import of file in gazebo
- _3.5 hours_ Working on `gazebo_ros2_pkg` to make it work with the version of `ros2_control` available in moveit. Changes published to a fork in personal repo.
- _0.5 hour_ Updating the simple arm package to use the new control for gazebo -> Problem gazebo publishes joint states -> need to find how to disable it as it is causing problem

### 16 Dec 2020

- _2 hour_ Developing a wrapper for the action server to remove duplicated code and make allow parameter.
- _2 hour_ Figuring out cmake and ament_cmake to build the library and link it
- _1 hour_ Trying to get gazebo to stop publishing joint states -> Remapping the gazebo controller does not help as the problem come from ros_control.
- _0.5 hour_ Testing the library with the webots packages

### 17 Dec 2020

- _1 hour_ Writing the status report

### 18 Dec 2020

- _1 hour_ Installing/ Compiling Unreal Engine

## Week 14

### 22 Dec 2020

- _2 hour_ Installing ros2 for unreal, Fixing rosbridge to work with ros-foxy but stuck because of an import error. but the module exist so waiting for official release until i come back to unreal
- _1 hour_ Figuring out how to disable the joint_state_publisher from ros_control. It can be done with either :
  - `ros2 service call /joint_state_controller/change_state lifecycle_msgs/srv/ChangeState "{transition: {id: 4}}"`
  - `ros2 lifecycle set /joint_state_controller deactivate`
- _1.5 hour_ Figuring out how to automatically update the action server if the parameter is changed. Fixing controller to change parameters. Need to find how to pass parameter without a node defined.

### 23 Dec 2020

- _1 hour_ Disabling JointState publisher by creating a node to subscribe to a the service. Handled parameter for the action server
- _1 hour_ Updating Ignition package and check if push have been made to implement control but no implementation exist
- _1 hour_ Fixing controller -> Some success arm moves but position do not corresponds to control -> Probably related to wrong PID config. Control achieved by listening to joint states without the need for a control server

### 26 Dec 2020

- _3 hour_ Implementing a pyside graph to show resource usage of selected process

### 27 Dec 2020

- _3.5 hour_ Continuation of previous day

## Week 15

### 28 Dec 2020

- _2 hour_ Added Dumping all of the process cpu/ram in csv file. Added the option to start with a list of process selected. Must think about switching to an headless version of the app.
- _1 hour_ Getting Ros to work on multiple machine

### 29 Dec 2020

- _1.5 hour_ Setting up ros 2 on windows and compiling the project there -> trouble because colcon wants a visual studio command prompt to build c++ and even then can't find some packages -> Resolved by only building simple arm which is just python. Also problem launching ros because the python path is hardcoded and even once changed still had problem until i restarted the computer.
- _1 hour_ Improving the vr publisher to publish each device on a topic. Topic discovery work out of the box so topic can be listened to on other machine withouth any problem.

## Week 16

### 5 Jan 2021

- _1 hours_ Weekly meeting
- _1.5 hour_ Setting up ros on second windows computer. Same problem as before.
- _1 hour_ Installing oculus software on second machine. Done in the background.
- _3.5 hour_ Fixing moveit controller to work with a subscription to the Vr controller hand topic. Fixing some offset and the directions since the axis where not the same

### 7 Jan 2021

- _2 hour_ Fixing gpu and hardware acceleration problem after update.

### 9 Jan 2021

- _2 hour_ Adding a No gui version of the simulation recorder and converted it to a ros package
- _1.5 hour_ Working on a spawner to launch all launch files and automatically close it once the process is done

### 10 Jan 2021

- _3.5 hour_ Completing the spawner to close after a message is displayed <- Could be refactor into a class but work as it is
- _1.5 hour_ Working on getting the monitor to dump the value after the spawner closes it

## Week 17

### 12 Jan 2021

- _1.5 hours_ Weekly call
- _1.5 hour_ Successfully dumping value thx to [stackoverflow](https://stackoverflow.com/a/40281422)
- _1 hour_ Fixing graph to add missing colormap and add label reordering
- _1.5 hour_ Refactoring the run recording as a ros node
- _1 hours_ Weekly meeting

### 13 Jan 2021

- _2 hours_ Porting Xavier Weiss' code at: [https://github.com/DEUCE1957/Automatic-Waste-Sorting](https://github.com/DEUCE1957/Automatic-Waste-Sorting) to ros2

### 14 Jan 2021

- _2.5 hours_ Figuring out how to spawn object in webots
- _1 hours_ Fix spawning in gazebo

### 15 Jan 2021

- _1.5 hours_ WIP : Multiple moveit controller

### 16 Jan 2021

- _3 hours_ Fixed moveit hand group not working-> [https://github.com/erdalpekel/panda_simulation/issues/20#issuecomment-691627697](https://github.com/erdalpekel/panda_simulation/issues/20#issuecomment-691627697)
   Updated fake joint to handle multiple node name
- _1 hour_ Fixing gazebo simulation, moving some executable to a new package. Fixed webots simulation hanging

### 17 Jan 2021

- _2 hours_ Added a way to get the cube position from everywhere using a service
- _2 hours_ WIP adding collision object in rviz from the spawned object. Need to adjust height for the table. Need to adjust spawning area for cube

## Week 18

### 19 Jan 2021

- _2 hours_ Weekly call
- _2 hours_ Finding out how to add get pose from gazebo -> loading a new plugin -> must be child of world called libgazebo_ros_state
- _2 hours_ Updating moveit controller to get the pose from the service: Using template to avoid code duplication but problem due to compiler not liking that one of the instance of the template do not have the variable has a member of the class
- _1 hours_ Weekly meeting

### 20 Jan 2021

- _1 hour_ Debugging moveit controller template

### 21 Jan 2021

- _2 hour_ Debugging moveit controller template. problem was due to wrong variable type <- Discovered by switching to function overload.
- _0.5 hour_ Removing panda and ground model from list. fixing location

## Week 19

### 26 Jan 2021

- _1 hours_ Weekly meeting
- _2 hours_ Updating webots spawner to make it compatible with the moveit_controller aka service matching those of gazebo

### 27 Jan 2021

- _2 hours_ Refactoring moveit_controller to have a node to handle collision for real time update aka splitting into 2 separate files.
- _1 hours_ Adding a publisher for the pose of the objective cube.

### 30 Jan 2021

- _1 hours_ Removing publisher as the planning scene already give the information
- _1 hours_ Fixing rviz collision as objects where added instead of being moved -> cause by variable not being cleared after each loop. Discovering that the move always fail due to robot being rotated by 180 degree so alway collide.
- _1 hours_ Fixing wrong rotation
- _2.5 hours_ Setting up pick and place. Couldn't use the ros1 approach as the move, pick, place function have yet to be implemented

### 31 Jan 2021

- _1 hours_ Fixing the collision to stop node creation spamming and cleaned up old files

## Week 20

### 2 Feb 2021

- _1 hours_ Weekly meeting
- _4.5 hours_ Trying to get the gripper to close without colliding with itself. Solved by removing the cube from the map and adding it once it's been let go
- _1 hours_ WIP using parameters set the publishing on or off.

### 3 Feb 2021

- _1.5 hours_ Trying async parameter call but it is still blocking. Switching to a a publisher/subscriber method
- _1.5 hours_ fixing run recording to use new parameters, updating pick and place to print error if not at the right location

## Week 21

### 8 Feb 2021

- _3 hours_ Fixing gripper closing yet again by adding sleep to make sure the object is removed. Fixing rviz path crashing due to move_group->move actually redoing a path. switching to execute.
- _1 hours_ Fixing run recording to use a certain number of iteration. Adding a timeout in case of failure
- _1 hours_ Updating for gazebo

### 9 Feb 2021

- _1 hour_ Weekly meeting
- _0.5 hour_ Figuring out why gazebo hand controller do not work -> no controller but no clue how to add more.
- _2 hour_ Trying new version of gazebo_ros2_control because apparently is now integrating moveit and gazebo -> header not found even after clean install from moveit -> Reverting to previous working version as even new version of moveit do not work with my current setup.
- _0.5 hour_ Figuring out the moveit_controller must be switched to hand_arm move group as this is what the controller is expecting or having two action server monitoring each a move group

### 10 Feb 2021

- _2.5 hour_ creating a script to plot the output of the run recording

### 11 Feb 2021

- _0.5 hour_ Fixing hand closing in gazebo by creating a second action server
- _0.5 hour_ Struggling to figure out the height difference between rviz and gazebo

## Week 22

### 19 Feb 2021

- _3 hour_ Adding velocity to the vr_publish node to comply with moveit servo.

### 20 Feb 2021

- _2 hour_ Fixing velocity and added button handling
- _2 hour_ Discovering moveit_servo now has pose control-> Rebuild moveit and making it work with current setup
- _1 hour_ Exploring reason why gazebo fail. Both controller somehow receive the trajectory which lead to error. movement crash when message "Goal was rejected by server" appears which is cause by my custom action server.

### 21 Feb 2021

- _2 hour_  Tracking yesterday error. Turns out that the value of use_spawn_obj parameter was not used ( because i was checking if it was defined and not the value) which lead to multiple instance of controller running at the same time. Also spawning multiple action server with different topic only work because they have the same node name.
- _1 hour_ WIP on fixing gazebo movement crashing after lifting.

## Week 23

### 22 Feb 2021

- _2 hour_  Still tracking gazebo movement crashing. I believe its due to referencing the action server of the hand that crashed when asked to open the hand.

### 23 Feb 2021

- _2 hour_  Weekly meeting
- _5 hour_ Still tracking the gazebo movement crashing. After implementing debugging (Mention in dissertation), the problem comes from moveit. Investigating more, it tries to reference a null pointer. Analyse with valgrind shows a lot of problems in moveit.
- _2 hour_  Implementing pose tracking from moveit to own repo -> problem with colcon not finding a package

### 24 Feb 2021

- _1.5 hour_  Trying to solve moveit_servo import inside vr controller. Gave up and moved the vr controller to the moveie_servo folder. I think they messed up the export libraries ?
- _0.5 hour_ Putting the file inside moveit_controller and symlinking inside the repo.
- _0.5 hour_ Testing vr controller with the occulus. Works much better. The experience is almost smooth.

### 25 Feb 2021

- _3 hour_ Playing with moveit servo. Using panda.launch works as it is pure servo control from joint states. Trajectory does not work because goal keep getting rejected by server (May have to do with the fact that different urdf are used). Position of the hand is based of center of the rift playground. Unable to get any kind of rotation although it should work.
  
### 26 Feb 2021

- _2 hour_  Fixed gazebo crashing midway. Problem was caused by the async call return value. So now i have a sync call in a separate thread.
- _2 hour_  WIP fixing hand opening. Opening, closing and reopening the hand at the start so that the gripper is in the right place. However during movement the gripper moves slightly to the right.
- _1 hour_  Fixing webots run by forcing controller to connect to the right robot-< that was what causing the timeout error.

### 27 Feb 2021

- _2 hour_  Fixing grapher to add smoothing. Recording demo in webots and gazebo.

## Week 24

### 1 March 2021

- _0.5 hour_  Weekly slides
- _1.5 hour_  Testing ignition and finding fixing it. Finding [ign_moveit2](https://github.com/AndrejOrsula/ign_moveit2) and testing it.

### 2 March 2021

- _1 hour_  Weekly meeting
- _1 hour_  Fixed quaternions

### 3 March 2021

- _3.5 hour_  Added the throw simulation to gazebo and webots

### 4 March 2021

- _4 hour_  Dissertation planning

### 6 March 2021

- _4 hour_  Dissertation writing

### 7 March 2021

- _4 hour_  Dissertation writing
  
## Week 30

### 8 March 2021

- _1 hour_  Weekly meeting
- _6 hour_  Dissertation writing
  
### 10 March 2021

- _1 hour_  Dissertation writing
- _1 hour_  Fixing grapher to handle missing programs at the start

### 11 March 2021

- _4 hour_  Dissertation writing

### 12 March 2021

- _2 hour_  Dissertation writing
  
### 13 March 2021

- _1.5 hour_  Fixing graph and recorder
- _1hour_  Added folder creation for recorder for automatic scripting
- _1.5 hour_  Dissertation writing

## Week 31

### 15 March 2021

- _2 hour_  Dissertation writing

### 16 March 2021

- _1 hour_  Weekly meeting
- _4 hour_  Dissertation writing

### 17 March 2021

- _3 hour_  Adding our own implementation of throw for ignition

### 18 March 2021

- _2 hour_  Fixing recorder and adding all the simulation. The ignition one still need fixing
- _1.5 hour_  Dissertation writing
  
### 19 March 2021

- _2 hour_  Fixing throw simulation in webots. Problem was the trajectory was not updated with the new value. Switching to pointer fixed it
- _2 hour_  Adding velocity control-> simulation goes much faster. Problem was missing joints limit

### 20 March 2021

- _5 hour_  Dissertation writing

## Week 32

### 22 March 2021

- _7 hour_  Fixing all the simulations

### 23 March 2021

- _1 hour_  Weekly meeting
- _5 hour_  Fixing the grapher and improve it
- _3 hour_  Dissertation writing

### 24 March 2021

- _4 hour_  Dissertation Writing

### 25 March 2021

- _2 hour_  Dissertation Writing
- _4 hour_  Fixing simulation for the last time

### 26 March 2021

- _5 hour_  Dissertation Writing

### 28 March 2021

- _3 hour_  Dissertation Writing and completed
  
## Week 33

### 29 March 2021

- _2 hour_  Dissertation reread

### 30 March 2021

- _3 hours_  Dissertation rereading

### 1 April 2021

- _1 hour_  Gerardo meeting concerning the dissertation
- _2 hours_  Fixing the commentary left by gerardo on the dissertation

### 2 April 2021

- _4 hours_  Writing vr code for testings, running the test and writing them in the dissertation

## Week 34

### 5 April 2021

- _4 hours_  Dissertation/Code Fixing and cleanup

### 6 April 2021

- _3 hours_  Fixing and repeating the VR simulation 5 times
- _4 hours_  Writing the presentation slides

### 7 April 2021

- _2 hours_  Practicing and recoding the presentation

### Total Hours = 366.0
