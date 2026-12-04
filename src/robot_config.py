import vex
from stddefs import *

global brain
brain = vex.Brain()
global master
master = vex.Controller()

# Right Drive
global drive_r1
right_rear = vex.Motor(vex.Ports.PORT1, vex.GearSetting.RATIO_6_1, False)
global drive_r2
right_front = vex.Motor(vex.Ports.PORT10, vex.GearSetting.RATIO_6_1, False)

global drive_r
drive_r = vex.MotorGroup(right_rear, right_front);

# Left Drive
global drive_l1
left_rear = vex.Motor(vex.Ports.PORT11, vex.GearSetting.RATIO_6_1, True)
global drive_l2
left_front = vex.Motor(vex.Ports.PORT20, vex.GearSetting.RATIO_6_1, True)

global drive
drive_l = vex.MotorGroup(left_rear, left_front)

global toggle
toggle = vex.Motor(vex.Ports.PORT8, vex.GearSetting.RATIO_6_1, True)

# Subsystem 3
global Rotator
Rotator = vex.Motor(vex.Ports.PORT9, vex.GearSetting.RATIO_18_1, False);

global Arm_l1
Arm_l1 = vex.Motor(vex.Ports.PORT15, vex.GearSetting.RATIO_6_1, False)
global Arm_l2
Arm_l2 = vex.Motor(vex.Ports.PORT5, vex.GearSetting.RATIO_6_1, True)

global Arm
Arm = vex.MotorGroup(Arm_l1, Arm_l2)

# Cylinders
global pnumatics
pnumatics = vex.DigitalOut(brain.three_wire_port.b)




# Sensors
global imu
imu = vex.Inertial(vex.Ports.PORT19)

# Globals
global all_globals
all_globals = TrackedGlobals(0, 10.75, (3600 / 3593.6))
