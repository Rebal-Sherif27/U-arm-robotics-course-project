# Phase 2 report summary

## Which Phase 2 report is this?

Two report versions are present in the supplied project files:

- The earlier **Phase_2_Progress_Report — Robotic Arm on a Linear Rail** is dated **30 October 2026**.
- The revised **T2_Phase_2_Technical_Progress_Report_Rebal_Sherif** is dated **10 November 2026**.

This summary follows the later, revised **10 November 2026** report. The 30 October document is an earlier report snapshot, not a date error to be silently overwritten.

## Scope and configuration

The project was reported as a three-revolute-joint arm mounted on a motorised linear rail. The rail contributes the fourth positioning DOF. The gripper is an auxiliary actuator and is not included in wrist-position FK/IK.

The course TA supplied the initial cut files used as fabrication inputs. Rebal developed the CAD assembly and mechanical layout around those files independently. The T2 assembly has some similarities to a publicly available GrabCAD model, but it is not identical and should not be described as an unchanged copy.

## Report-era geometry

| Parameter | Value |
|---|---:|
| Base-axis horizontal offset, l0 | 10.0 mm |
| Base-to-shoulder vertical distance, h1 | 129.0 mm |
| Base-to-shoulder horizontal offset, l1 | 30.2 mm |
| Upper arm, l2 | 160.0 mm |
| Forearm, l3 | 160.0 mm |
| Inner four-bar crank, l31 | 47.8 mm |
| Outer crank, l3o | 60.0 mm |
| Rear parallel link, l4 | 160.0 mm |
| Wrist/tool offsets, l5 and d5 | 0 mm in this model |

The reported Cartesian endpoint is the wrist, not the gripper fingertip TCP.

## Rail movement allowance

The **850 mm value is the permitted robot/carriage movement along the rail**, not the overall physical rail length. To describe the full rail assembly length, add the robot base diameter to the 850 mm permitted movement; the base diameter is not specified in this report summary.

## Phase 2 controller snapshot

The revised 10 November report describes direct ESP32 servo PWM, an L298N rail driver, encoder feedback and a home switch.

| Function | Revised Phase 2 report assignment |
|---|---|
| Base / shoulder / elbow servo signals | GPIO 5 / 2 / 4 |
| Rail motor direction | GPIO 27 / 14 |
| Encoder A / B | GPIO 32 / 33 |
| Home switch | GPIO 19 |
| Base range | 35–180° |
| Shoulder range | 0–100° |
| Elbow range | 0–125° |

The report says the earlier PCA9685 approach was abandoned during initial testing because I²C communication could not be established reliably. It describes an XL4016-regulated external servo supply and a common signal ground.

These are historical Phase 2 values, not the final firmware pin map. The later `yarab.ino` source uses a PCA9685, a different encoder/home mapping and wider shoulder limits. Do not combine settings from different revisions.

## Software and validation

The report identifies three cooperating pieces: `kinematics.py` (four-bar FK and fixed-rail IK), ESP32 firmware (servo and rail actuation, homing and encoder count), and `Python_Powered_GUI.py` (Tkinter interface, FK/IK and HTTP commands over the `RobotArm` access point).

The rail coordinate was entered manually in FK/IK. The report explicitly says the encoder counts-per-millimetre and usable travel were not confirmed sufficiently for closed-loop absolute rail positioning. It also says there was no confirmed far-end limit switch.

## Privacy note

The student ID and former shared Wi-Fi password from the original report are intentionally not repeated in this summary.
