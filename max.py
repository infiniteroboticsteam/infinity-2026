from pybricks.tools import run_task, wait
from library import set_drivebase
from robot_config import DRIVE_BASE, LEFT_ATTACHMENT, RIGHT_ATTACHMENT

async def main():
	await LEFT_ATTACHMENT.run_angle(10000, -180)
if __name__ == "__main__":
	run_task(main()) 
