from robot_config import *
from movement import *
from time import sleep
import asyncio

def autonomous():
    brain.screen.clear_screen()

    # drive_straight(20, 50, 50)
    # drive_straight(-20, 50, 50)
    # sleep(1)

    # drive_turn(90, 5, 50, 50, True)


    while(brain.timer.time() < 5000):
        drive_l.spin(vex.FORWARD, 10, vex.PERCENT)
        drive_r.spin(vex.FORWARD, 10, vex.PERCENT)
        
        vex.wait(100, vex.MSEC)

    while(brain.timer.time() > 5000 and brain.timer.time() < 10000):
        drive_l.spin(vex.REVERSE, 10, vex.PERCENT)
        drive_r.spin(vex.REVERSE, 10, vex.PERCENT)
        
        vex.wait(100, vex.MSEC)

    if(brain.timer.time() > 10000):
        Arm.spin_for(vex.FORWARD, 90, vex.DEGREES)
        drive_r.stop()
        drive_l.stop()
        # Arm.stop()
        Arm.spin_for(vex.REVERSE, 90, vex.DEGREES)
        pnumatics.set(True)