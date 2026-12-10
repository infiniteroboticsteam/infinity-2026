
from pybricks.tools import multitask, run_task, wait
from robot_config import DRIVE_RIGHT, LEFT_ATTACHMENT, RIGHT_ATTACHMENT

from library import set_drivebase
from robot_config import DRIVE_BASE

async def M15():
    # Initialize gyro control and drive settings.
    DRIVE_BASE.use_gyro(True)
    await set_drivebase()
    DRIVE_BASE.settings(
        straight_speed=500,
        straight_acceleration=300,
        turn_rate=500,
        turn_acceleration=400,
    )

    # Curve into the mission area.
    await DRIVE_BASE.curve(670,50)
    await set_drivebase()
    DRIVE_BASE.settings(
        straight_speed=200,
        straight_acceleration=100,
        turn_rate=500,
        turn_acceleration=400,
    )
    await DRIVE_BASE.straight(240)
    # Operate the right attachment and adjust the robot's position.
    await RIGHT_ATTACHMENT.run_angle(300,77)
    await DRIVE_BASE.curve(-50,53)
    #await DRIVE_BASE.curve(90,5)
    await DRIVE_BASE.straight(110)
    await wait(1000)

    # Back away and turn to finish the route.
    await DRIVE_BASE.straight(-48)
    await DRIVE_BASE.turn(32)
    await set_drivebase()
    DRIVE_BASE.settings(
        straight_speed=900,
        straight_acceleration=900,
        turn_rate=500,
        turn_acceleration=400,
    )
    await DRIVE_BASE.straight(-800)
    #await DRIVE_BASE.curve(-1300,40)
    #await DRIVE_RIGHT.run_angle(360, 260)

    """

    await DRIVE_BASE.straight(-55)
    await DRIVE_BASE.turn(30)
    await DRIVE_BASE.curve(-1000,50)
   """
if __name__ == "__main__":
    run_task(M15())