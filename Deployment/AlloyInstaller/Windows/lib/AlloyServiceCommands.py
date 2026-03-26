from subprocess import run as subprocess_run
from time import sleep


def restart_alloy():
    print("\nRestarting Alloy service...")
    subprocess_run(["powershell", "-Command", "Restart-Service -Name 'Alloy'"], check=True)
    sleep(0.5)
    print("Alloy service restarted!")
    