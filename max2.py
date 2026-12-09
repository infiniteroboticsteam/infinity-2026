from pybricks.tools import run_task, wait
from library import set_drivebase
from robot_config import DRIVE_BASE, DRIVE_LEFT, LEFT_ATTACHMENT, RIGHT_ATTACHMENT

async def main():
	DRIVE_BASE.settings(
        straight_speed=400,
        straight_acceleration=400,
        turn_rate=500,
        turn_acceleration=400,
    )
	await DRIVE_BASE.arc(-675,-60)
	await DRIVE_LEFT.run_angle(300,-250)
	DRIVE_BASE.settings(
        straight_speed=100,
        straight_acceleration=100
    )
	await DRIVE_BASE.straight(-200)
	await wait(500)
	await LEFT_ATTACHMENT.run_angle(100, -180)
	
	await DRIVE_BASE.turn(45)
	DRIVE_BASE.settings(
        straight_speed=100,
        straight_acceleration=400
    )
	await wait (500)
	await DRIVE_BASE.straight(200)
	DRIVE_BASE.settings(
        straight_speed=900,
        straight_acceleration=900
    )
	await DRIVE_BASE.straight(400)
if __name__ == "__main__":
	run_task(main()) 
