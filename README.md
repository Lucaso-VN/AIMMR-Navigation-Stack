# AIMMR Navigation Stack

Autonomous navigation and mapping stack for the **Autonomous Industrial Mobile Manipulator Robot (AIMMR)**, developed using **ROS 2 Humble**, **RTAB-Map**, and **Navigation2 (Nav2)**.

This repository contains the ROS 2 packages, navigation configurations, launch files, robot description components, and custom path-planning modules developed for the autonomous mobile platform of the AIMMR system.

---

## Overview

The **Autonomous Industrial Mobile Manipulator Robot (AIMMR)** combines a mobile robotic platform with a 6-DOF manipulator for autonomous industrial applications.

The navigation system is designed to provide autonomous mapping, localization, path planning, and obstacle avoidance for the mobile platform.

The system integrates:

- **Wheel encoder odometry** for robot motion estimation
- **Intel RealSense D435 RGB-D camera** for depth-based perception and RTAB-Map localization
- **RPLiDAR A1M8** for 2D obstacle detection and navigation
- **RTAB-Map** for RGB-D SLAM and localization
- **Nav2** for autonomous navigation
- Custom **IPSO** global path planning
- Custom **IDWA/DWA** local path planning

A key part of the system is the use of RTAB-Map to reduce accumulated odometry drift. When the robot revisits a previously observed area, depth information from the RGB-D camera allows RTAB-Map to recognize the known environment and correct the estimated robot pose.

---

## System Architecture

The overall navigation architecture is illustrated below:

```text

                         ┌──────────────────────┐
                         │      ROS 2 Humble    │
                         └───────────┬──────────┘
                                     │
                    ┌────────────────┴────────────────┐
                    │                                 │
             ┌──────▼──────┐                  ┌───────▼───────┐
             │  RTAB-Map   │                  │     Nav2      │
             │    SLAM     │                  │  Navigation   │
             └──────┬──────┘                  └───────┬───────┘
                    │                                 │
             Map / Localization                 Path Planning
                    │                                 │
                    └────────────────┬────────────────┘
                                     │
                             ┌───────▼────────┐
                             │ Mobile Robot   │
                             │ Base Control   │
                             └───────┬────────┘
                                     │
                  ┌──────────────────┼──────────────────┐
                  │                  │                  │
               LiDAR             RGB-D Camera      Wheel Encoders
                  │                  │                  │
                  │                  │                  │
                  └──────────────────┼──────────────────┘
                                     │
                               Sensor Data
