
from pybricks.tools import multitask, run_task, wait
from robot_config import DRIVE_RIGHT, LEFT_ATTACHMENT, RIGHT_ATTACHMENT

from library import set_drivebase
from robot_config import DRIVE_BASE

async def M14():
    # Initialize gyro control and drive settings.
    DRIVE_BASE.use_gyro(True)
    await set_drivebase()
    DRIVE_BASE.settings(
        straight_speed=500,
        straight_acceleration=300,
        turn_rate=100,
        turn_acceleration=400,
    )

    # Move the left attachment into its mission position.
    await LEFT_ATTACHMENT.run_angle(100, 130)
    #await DRIVE_BASE.straight(300)
    #await DRIVE_BASE.straight(-280) 

if __name__ == "__main__":
    run_task(M14())