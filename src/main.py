# ---------------------------------------------------------------------------- #
#                                                                              #
# 	Module:       main.py                                                      #
# 	Author:       lanieregan                                                   #
# 	Created:      2/3/2026, 3:57:08 PM                                         #
# 	Description:  V5 project                                                   #
#                                                                              #
# ---------------------------------------------------------------------------- #

# --------------------------------------------------
# VEX Push Back - 2 Motor Competition Program
# --------------------------------------------------



from vex import *

# Brain and Controller
brain = Brain()
controller = Controller()

# Motors
left_motor = Motor(Ports.PORT1, GearSetting.RATIO_18_1, False)
right_motor = Motor(Ports.PORT10, GearSetting.RATIO_18_1, True)

# Drivetrain
drivetrain = DriveTrain(left_motor, right_motor, 319.19, 295)


# ---------------- AUTONOMOUS ----------------
def autonomous():
    brain.screen.clear_screen()
    brain.screen.print("Autonomous Mode")

    # Set speed
    drivetrain.set_drive_velocity(70, PERCENT)

    # Push blocks forward
    drivetrain.drive_for(FORWARD, 40, INCHES)

    wait(200, MSEC)

    # Back up
    drivetrain.drive_for(REVERSE, 12, INCHES)


# ---------------- DRIVER CONTROL ----------------
def user_control():
    brain.screen.clear_screen()
    brain.screen.print("Driver Control")

    while True:

        # Joystick values
        forward = controller.axis3.position()
        turn = controller.axis1.position()

        # Deadzone (prevents drifting)
        if abs(forward) < 5:
            forward = 0

        if abs(turn) < 5:
            turn = 0

        # Arcade drive math
        left_speed = forward + turn
        right_speed = forward - turn

        # Move motors
        left_motor.spin(FORWARD, left_speed, PERCENT)
        right_motor.spin(FORWARD, right_speed, PERCENT)

        # Conveyor (R1)
        if controller.buttonR1.pressing():
            conveyer_motor.spin(FORWARD, 100, PERCENT)
        else:
            conveyer_motor.stop()

        # Front motor (L1)
        if controller.buttonL1.pressing():
            front_motor.spin(FORWARD, 100, PERCENT)
        else:
            front_motor.stop()


        wait(20, MSEC)


# ---------------- COMPETITION SETUP ----------------
comp = Competition(user_control, autonomous)

# Startup screen
brain.screen.clear_screen()
brain.screen.print("Ready for Competition")
