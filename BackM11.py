
from pybricks.tools import multitask, run_task, wait
from robot_config import DRIVE_RIGHT, LEFT_ATTACHMENT, RIGHT_ATTACHMENT

from library import set_drivebase
from robot_config import DRIVE_BASE

async def BackM11():
    # Initialize gyro control and drive settings.
    DRIVE_BASE.use_gyro(True)
    await set_drivebase()
    DRIVE_BASE.settings(
        straight_speed=900,
        straight_acceleration=900,
        turn_rate=500,
        turn_acceleration=400,
    )

    # Approach the target and align the robot.
    await DRIVE_BASE.straight(490)
    await DRIVE_BASE.turn(-53)
    #The one was 300
    
    await DRIVE_BASE.straight(-500)

   
if __name__ == "__main__":
    run_task(BackM11())