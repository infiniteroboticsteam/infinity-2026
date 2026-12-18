from pybricks.tools import run_task, wait
from library import set_drivebase
from robot_config import DRIVE_BASE, DRIVE_LEFT, LEFT_ATTACHMENT, RIGHT_ATTACHMENT

async def M9_Max():
    await set_drivebase()
    DRIVE_BASE.settings(
        straight_speed=700,
        straight_acceleration=700,
        turn_rate=400,
        turn_acceleration=400,
    )
    DRIVE_BASE.use_gyro(True)
    await DRIVE_BASE.arc(-600,-68)
    await DRIVE_LEFT.run_angle(300,-280)
    await set_drivebase()
    DRIVE_BASE.settings(
        straight_speed=400,
        straight_acceleration=300
    )
    await DRIVE_BASE.straight(-300)
    await wait(500)
    await LEFT_ATTACHMENT.run_angle(400, -160)

    await set_drivebase()
    DRIVE_BASE.settings(
        turn_rate=600,
        turn_acceleration=400,
    )
    
    await DRIVE_BASE.turn(35)
    await set_drivebase()
    DRIVE_BASE.settings(
        straight_speed=100,
        straight_acceleration=400
    )
    await wait (500)
    await DRIVE_BASE.straight(200)
    await set_drivebase()
    DRIVE_BASE.settings(
        straight_speed=900,
        straight_acceleration=900
    )
    await DRIVE_BASE.straight(650)
if __name__ == "__main__":
    run_task(M9_Max())