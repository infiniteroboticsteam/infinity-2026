from pybricks.tools import multitask, run_task, wait
from robot_config import DRIVE_LEFT, DRIVE_RIGHT, LEFT_ATTACHMENT, RIGHT_ATTACHMENT

from library import set_drivebase
from robot_config import DRIVE_BASE

async def M9():

    # Initialize gyro control and drive settings.
    await set_drivebase()
    DRIVE_BASE.settings(
        straight_speed=400,
        straight_acceleration=400,
        turn_rate=500,
        turn_acceleration=400,
    )
    DRIVE_BASE.use_gyro(True)

    # Approach the platform while moving the left attachment.
    await multitask(
        #DRIVE_LEFT.run_angle(300, 220),
        DRIVE_BASE.arc(-750, -52),
        LEFT_ATTACHMENT.run_angle(200, -85)
    )
    #await DRIVE_BASE.arc(-750,-52)
    await DRIVE_LEFT.run_angle(300,-220)

    await DRIVE_BASE.straight(-450)
    #await DRIVE_BASE.straight(80)
    #await DRIVE_BASE.straight(-20)

    # Reposition the attachment and make a precise turn.
    await LEFT_ATTACHMENT.run_angle(200, 60)
    await DRIVE_BASE.turn(20)
    await set_drivebase()
    DRIVE_BASE.settings(
        straight_speed=100,
        straight_acceleration=100,
        turn_rate=500,
        turn_acceleration=400,
    )
    await DRIVE_BASE.straight(150)
    await DRIVE_BASE.turn(25)
    await set_drivebase()
    DRIVE_BASE.settings(
        straight_speed=800,
        straight_acceleration=800,
        turn_rate=500,
        turn_acceleration=400,
    )

    # Drive forward to complete the platform route.
    await DRIVE_BASE.straight(750)

    #DRIVE_BASE.distance_control.limits(speed=500, acceleration=800, torque=1000)

    #await DRIVE_BASE.straight(600)
    #await DRIVE_BASE.straight(-20)
    #await DRIVE_BASE.straight(20)
    #await DRIVE_BASE.straight(-20)
    #await DRIVE_BASE.straight(20)

    #await DRIVE_BASE.straight(-150)
    #await DRIVE_BASE.turn(40)
    #await DRIVE_BASE.straight(-800)
    #await DRIVE_BASE.arc(-1000,-70)
    #await RIGHT_ATTACHMENT.r5n_angle(1000, -180)
    #await RIGHT_ATTACHMENT.run_angle(1000, -90),
    #await DRIVE_BASE.straight(790),

    #RIGHT_ATTACHMENT.control.limits(
    #    speed=1100,
    #    acceleration=20000,
    #    torque=1000,
    #)
    #await RIGHT_ATTACHMENT.run_angle(1000, 180)    
    #await DRIVE_BASE.straight(-800),

if __name__ == "__main__":
    run_task(M9())