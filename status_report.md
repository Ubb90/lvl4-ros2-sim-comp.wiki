
## *Robot Control through VR movement* 
#### *Florent Audonnet* 
#### *2330834A* 

## Proposal
### Motivation
Virtual Reality (VR) has been an upcoming technology that is getting more focus. It allows a greater precision for controlling and imitating human movement. Thus it can be be used to great effect in robotics. Especially for robotic arm movement as it allows to use the robot hand as if it was an extension of the user's own hand. 
The Robot Operating System 2 (ROS2) is the updated version of the the well know robot operating system. However it is still in heavy development and the state of different simulator vary greatly. Thus a way to compare the performance of each simulators available for it will greatly help the community.  


### Aims

This project aims to implement a way to interface a Virtual Reality controller with a simulated robot. Then to compare the performance of that implementation in different ROS2 compatible simulator.


## Progress
- Virtual Reality Controller data published to a ROS node for HTC VIVE
- Ignition Simulator not developed far enough yet to support joint control through pid
- Webots simulation and control through ROS action of panda and UR10 robot
- Gazebo simulation and control through ROS action of panda and UR10 robot
- Integration of moveit2 for webot
- WIP integration of moveit2 and gazebo

## Problems and risks
### Problems

- Lack of documentation / examples
- Bleeding edge packages so unstable or not yet developed functionality
- Having to modify / fork repository and make my own changes to the library to make them work -> lots of time spend of that
- Lots of time spent on research how to fix problem
- Not a lot of knowledge in c++ for ROS
- Oculus VR headset not compatible with linux

### Risks

- Not enough simulators working for ROS2 -> will move to ROS1 and compare both
- No clear way to compare each simulators -> Find other method of performance such as accuracy.


## Plan

### Semester 2

**In parallel**: 
- Defining a testing suite to record performance (2 Week)
- Find and test unity and unreal port of ROS2. If they do not work moving to ROS1 to compare performance there too (5 Week)
- Integrate the Oculus rift publishing from another machine. (1 week)
Deliverable : Graphs of the performance of each simulators for pick and place task prerecorded in VR

**Sequential**:
- Writing the dissertation (2 Weeks)
