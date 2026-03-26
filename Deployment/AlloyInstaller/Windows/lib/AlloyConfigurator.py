from lib import Regexp
from time import sleep
import winreg
from winreg import HKEY_LOCAL_MACHINE, CreateKey, CloseKey, SetValueEx, REG_MULTI_SZ
from subprocess import run as subprocess_run
from socket import gethostname

def set_alloy_reg():
	key_path = r"SOFTWARE\GrafanaLabs\Alloy"

	arguments = [
		r"run",
		r"C:\Program Files\GrafanaLabs\Alloy\configs",
		r"--storage.path=C:\ProgramData\GrafanaLabs\Alloy\data",
		r"--disable-reporting",
		r"--server.http.listen-addr=127.0.0.1:12345",
	]

	try:
		# Create or edit regedit-key
		key = CreateKey(HKEY_LOCAL_MACHINE, key_path)

		# Set REG_MULTI_SZ value
		SetValueEx(key, "arguments", 0, REG_MULTI_SZ, arguments)
		CloseKey(key)
		print("Registry key set successfully!")
	except Exception as e:
		print(f"Failed to set registry key: {e}")

def run_alloy_configurator(instance_name_regex, instance_location_regex, output_config_path, template_config_path, no_list, yes_list):
	correct = False
	instance_name_correct = False
	instance_location_correct = False
	
	hostname = gethostname()
	if Regexp.check_input(hostname, instance_name_regex):
		user_decide_auto_hostname = False
		while not user_decide_auto_hostname:
			print(f"\nHostname detected: {hostname}")
			use_hostname = input("Do you want to use the hostname as instance name? [Y/N]: ")
			if use_hostname.lower() in yes_list or use_hostname.lower() == "":
				instance_name = hostname
				instance_name_correct = True
				user_decide_auto_hostname = True
			elif use_hostname.lower() in no_list:
				user_decide_auto_hostname = True
			else:
				print("Input not recognized. Please try again.")
	while not correct:
		while not instance_name_correct:
			instance_name = input("\nInstance name: ").upper()
			if Regexp.check_input(instance_name, instance_name_regex):
				instance_name_correct = True
			else:
				print("Instance name not accepted. \nThe instance name must contain between 3 and 30 characters (letters, numbers, or hyphens). \nHyphens are the only symbol allowed.")
		while not instance_location_correct:
			instance_location = input("\nInstance location: ").upper()
			if Regexp.check_input(instance_location, instance_location_regex):
				instance_location_correct = True
			else:
				print("Instance location not accepted. \nInstance location must contain exactly 3 letters. \nNo numbers or symbols allowed.")

		correct_answer = input(f"\nName: {instance_name}\nLocation: {instance_location}\n\nAre these options correct? [Y/N]: ").lower()
		if correct_answer in yes_list:
			correct = True
			print("\nConfiguring Alloy...")
			sleep(0.5)
			# Replace the placeholders in the template config file with the user input and save it to the output path
			content = template_config_path.read_text(encoding="utf-8")
			content = content.replace("__INSTANCE_NAME__", instance_name)
			content = content.replace("__INSTANCE_LOCATION__", instance_location)

			# Create the output directory if it doesn't exist
			output_config_path.parent.mkdir(parents=True, exist_ok=True)

			# Write the modified content to the output config file
			output_config_path.write_text(content, encoding="utf-8")
			print("Alloy configured!")
			sleep(0.1)
			print("\nConfiguring registry...")
			set_alloy_reg()
			sleep(0.5)
			print("\nRestarting Alloy service...")
			subprocess_run(["powershell", "-Command", "Restart-Service -Name 'Alloy'"], check=True)
			sleep(0.5)
			print("Alloy service restarted!")
			sleep(2)
			print("\nAlloy successfully configured!")
			return
		elif correct_answer in no_list:
			instance_name_correct = False
			instance_location_correct = False
			print("Try again.")
		else:
			print("input not recognized. Please try again.")