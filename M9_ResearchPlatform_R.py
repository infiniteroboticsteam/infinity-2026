from pybricks.tools import multitask, run_task, wait
from robot_config import DRIVE_LEFT, DRIVE_RIGHT, LEFT_ATTACHMENT, RIGHT_ATTACHMENT

from library import set_drivebase
from robot_config import DRIVE_BASE

async def M9():

    # Initialize gyro control and drive settings.
    await set_drivebase()
    DRIVE_BASE.settings(
        straight_speed=500,
        straight_acceleration=500,
        turn_rate=500,
        turn_acceleration=400,
    )
    DRIVE_BASE.use_gyro(True)

    # Approach the platform and operate the left attachment.
    await DRIVE_BASE.arc(-650,-60)
    await DRIVE_LEFT.run_angle(300,-270)

    # Back away, then reset settings for precise repositioning.
    await DRIVE_BASE.straight(-450)
    #await DRIVE_BASE.straight(70)
    #await DRIVE_BASE.straight(-70)
    await set_drivebase()
    DRIVE_BASE.settings(
        straight_speed=100,
        straight_acceleration=100,
        turn_rate=500,
        turn_acceleration=400,
    )

    # Turn into position and drive forward to finish the route.
    await DRIVE_BASE.straight(150)
    await DRIVE_BASE.turn(40)
    await set_drivebase()
    DRIVE_BASE.settings(
        straight_speed=800,
        straight_acceleration=800,
        turn_rate=500,
        turn_acceleration=400,
    )

    await DRIVE_BASE.straight(750)


if __name__ == "__main__":
    run_task(M9())