import vex
from robot_config import *
from util import *
from vex import Controller

# Constants
TNK = 0
TSA = 1
OSA = 2

def opcontrol():
    SENSITIVITY = 0.85

    # Set up edge detection
    fold_switch = EdgeDetection(False)
    wing_r_switch = EdgeDetection(False)
    wing_l_switch = EdgeDetection(False)

    # Reset drive velocity
    drive_l.stop(vex.COAST)
    drive_r.stop(vex.COAST)

    while(True):
        # Drivetrain
        opdrive(TSA, 1.0, SENSITIVITY)

        # Elevation
        hang.spin(vex.FORWARD, (btn_right() - btn_y()) * 100, vex.PERCENT)

        # Set a "shift" key
        shifted = btn_l2()

        # Base layer
        if not shifted:
            # Intake
            intake.spin(vex.FORWARD, (btn_r1() - btn_r2()) * 100, vex.PERCENT)
            # Change intake height
            intake_fold.set(fold_switch.is_redge(btn_l1()))

        # Shifted layer
        if shifted:
            # Wings
            wing_l.set(wing_l_switch.is_redge(btn_l1()))
            wing_r.set(wing_r_switch.is_redge(btn_r1()))

        vex.wait(20, vex.MSEC)

def opdrive(control_scheme, speed_mod, turn_mod):
    # Tank drive
    if control_scheme == TNK:
        drive_r.spin(vex.FORWARD, axis_ry() * speed_mod, vex.PERCENT)
        drive_l.spin(vex.FORWARD, axis_lx() * speed_mod, vex.PERCENT)
    # Two stick arcade
    elif control_scheme == TSA:
        drive_r.spin(vex.FORWARD, (axis_lx() - axis_rx() * turn_mod) * speed_mod, vex.PERCENT)
        drive_l.spin(vex.FORWARD, (axis_lx() + axis_rx() * turn_mod) * speed_mod, vex.PERCENT)
    # One stick arcade
    elif control_scheme == OSA:
        drive_r.spin(vex.FORWARD, (axis_ly() - axis_lx() * turn_mod) * speed_mod, vex.PERCENT)
        drive_l.spin(vex.FORWARD, (axis_ly() + axis_lx() * turn_mod) * speed_mod, vex.PERCENT)
# Infinite loop to continuously read controller and update motors
while True:
    # Get joystick values (adjust axis numbers to match your controller setup)
    # Axis 3 = Left stick vertical (forward/backward)
    # Axis 4 = Left stick horizontal (strafe left/right)
    # Axis 1 = Right stick horizontal (turn)
    forward = Controller.axis3.position()
    strafe = Controller.axis_lx.position()
    turn = Controller.axis1.position()
    
    # Calculate individual motor speeds
    # Front Left: forward + strafe + turn
    fl_speed = forward + strafe + turn
    # Rear Left: forward - strafe + turn
    rl_speed = forward - strafe + turn
    # Front Right: forward - strafe - turn
    fr_speed = forward - strafe - turn
    # Rear Right: forward + strafe - turn
    rr_speed = forward + strafe - turn
    
    # Apply speeds to motors
    rear_left.spin(vex.FORWARD, fl_speed, vex.PERCENT)
    rear_left.spin(vex.FORWARD, rl_speed, vex.PERCENT)
    front_right.spin(vex.FORWARD, fr_speed, vex.PERCENT)
    rear_right.spin(vex.FORWARD, rr_speed, vex.PERCENT)
    
    # Short delay to prevent CPU overuse
    wait(20, MSEC)