
from pybricks.tools import multitask, run_task, wait
from robot_config import DRIVE_RIGHT, LEFT_ATTACHMENT, RIGHT_ATTACHMENT

from library import set_drivebase
from robot_config import DRIVE_BASE

async def M4():
    # Initialize gyro control and drive settings.
    DRIVE_BASE.use_gyro(True)
    await set_drivebase()
    DRIVE_BASE.settings(
        straight_speed=500,
        straight_acceleration=300,
        turn_rate=100,
        turn_acceleration=400,
    )

    # Drive forward while raising the right attachment.
    await multitask(
            RIGHT_ATTACHMENT.run_angle(360, 180),
            DRIVE_BASE.straight(650),
    )

    # Turn, approach the target, and reset the attachment.
    await DRIVE_BASE.turn(-48)
    await wait(1500)
    await DRIVE_BASE.straight(130)
    await RIGHT_ATTACHMENT.run_angle(360, -60)

    # Curve away to finish the route.
    await DRIVE_BASE.curve(-350, -160)
if __name__ == "__main__":
    run_task(M4())