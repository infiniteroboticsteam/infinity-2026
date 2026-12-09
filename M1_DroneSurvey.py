from pybricks.tools import multitask, run_task, wait
from pybricks.parameters import Stop
from library import set_drivebase
from robot_config import DRIVE_BASE, LEFT_ATTACHMENT

async def M1():
	# Enable gyro control and configure the drivebase.
	DRIVE_BASE.use_gyro(True)

	await set_drivebase()
	DRIVE_BASE.settings(
		straight_speed=400,
		straight_acceleration=200,
		turn_rate=600,
		turn_acceleration=600,
	)
	# Drive forward while operating the left attachment.
	print("Driving forward 680 mm while moving the attachment")
	await multitask(
		LEFT_ATTACHMENT.run_angle(180, 127),
		DRIVE_BASE.straight(685),
	)

	# Make small position and heading corrections.
	await DRIVE_BASE.straight(-15)
	await DRIVE_BASE.turn(-25)
	await wait(1000)
	await DRIVE_BASE.straight(25)
	await wait(1000)
	await DRIVE_BASE.turn(-29)

	# Turn toward the next task and drive away from the mission area.
	print("Turning 55 degrees")
	await DRIVE_BASE.turn(55)
	await set_drivebase()
	DRIVE_BASE.settings(
		straight_speed=500,
		straight_acceleration=600,
		turn_rate=200,
		turn_acceleration=300,
	)
	print("Driving backward 514 mm toward the next task")
	await DRIVE_BASE.straight(-800)

	# Confirm the route is complete.
	print("Return complete")

if __name__ == "__main__":
	run_task(M1())
