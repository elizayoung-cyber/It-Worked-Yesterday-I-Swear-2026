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
    left_front.stop(vex.COAST)
    right_front.stop(vex.COAST)
    left_rear.stop(vex.COAST)
    right_rear.stop(vex.COAST)

    pnumatics.set(True)
    claw_open = True
    Arm.stop(vex.BRAKE)
    while(True):
        # Drivetrain
        # opdrive(TSA, 1.0, SENSITIVITY)

        throttle = master.axis3.position()
        strafe = master.axis4.position()
        turn = master.axis1.position() / 3.0

        if abs(throttle) < 5:
            throttle = 0
        if abs(strafe) < 5:
            strafe = 0
        if abs(turn) < 5:
            turn = 0

        lf_speed = throttle + turn - strafe
        rf_speed = throttle  - turn + strafe
        lr_speed = throttle  + turn + strafe
        rr_speed = throttle  - turn - strafe

        left_front.spin(vex.FORWARD, lf_speed, vex.PERCENT)
        right_front.spin(vex.FORWARD, rf_speed, vex.PERCENT)
        left_rear.spin(vex.FORWARD, lr_speed, vex.PERCENT)
        right_rear.spin(vex.FORWARD, rr_speed, vex.PERCENT)

        if btn_r1():
            Arm.spin(vex.FORWARD, 100, vex.PERCENT)
        elif btn_r2():
            Arm.spin(vex.REVERSE, 100, vex.PERCENT)
        else:
            Arm.stop()

            
        if btn_up():
            Rotator.spin(vex.FORWARD, 100, vex.PERCENT)
        elif btn_down():
            Rotator.spin(vex.REVERSE, 100, vex.PERCENT)
        else:
            Rotator.stop()

        if btn_l1() and claw_open:
            pnumatics.set(False)
            claw_open = False
            vex.wait(500, vex.MSEC)
        elif btn_l1() and not claw_open:
            pnumatics.set(True)
            claw_open = True
            vex.wait(500, vex.MSEC)

        if btn_x():
            toggle.spin(vex.FORWARD, 40, vex.PERCENT)
        elif btn_b():
            toggle.spin(vex.REVERSE, 40, vex.PERCENT)
        else:
            toggle.stop()  
        # # Elevation
        # hang.spin(vex.FORWARD, (btn_right() - btn_y()) * 100, vex.PERCENT)

        # # Set a "shift" key
        # shifted = btn_l2()

        # # Base layer
        # if not shifted:
        #     # Intake
        #     intake.spin(vex.FORWARD, (btn_r1() - btn_r2()) * 100, vex.PERCENT)
        #     # Change intake height
        #     intake_fold.set(fold_switch.is_redge(btn_l1()))

        # # Shifted layer
        # if shifted:
        #     # Wings
        #     wing_l.set(wing_l_switch.is_redge(btn_l1()))
        #     wing_r.set(wing_r_switch.is_redge(btn_r1()))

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
