from time import sleep
import msvcrt				#Windows - wait for key press
from sys import exit, executable
import ctypes				#Admin rights check
from pathlib import Path	#Path handling
from lib import Regexp, AlloyInstaller, AlloyConfigurator, GetPath, AdminCheck
import AdvancedConfiguration


BASE_PATH = GetPath.get_base_path()
INSTALLER_PATH = BASE_PATH / "AlloyInstaller" / "alloy-installer-windows-amd64.exe" #(r"C:\Program Files\GrafanaLabs\Alloy")
TEMPLATE_CONFIG_PATH = BASE_PATH /"AlloyConfig" / "MES.alloy"
OUTPUT_CONFIG_PATH = Path(r"C:\Program Files\GrafanaLabs\Alloy\configs\MES.alloy")
INSTANCE_NAME_REGEX = r"^[A-Za-z0-9-]{0,30}$"
INSTANCE_LOCATION_REGEX = r"^[A-Za-z0-9]{3}$"

# admin_rights = is_admin()

if not AdminCheck.is_admin():
	print("This installer requires administrator privileges.\nA UAC prompt will appear...")
	ctypes.windll.shell32.ShellExecuteW(None, "runas", executable, __file__, None, 1)
	sleep(1)
	exit()
		
print("Welcome to Alloy installer\n")

sleep(1)

alloy_installer = True
alloy_configurator = True

yes_list = ["y", "yes"]
no_list = ["n", "no"]

while alloy_installer:
	install_alloy = input("Do you want to install Alloy? [Y/N]: ").lower()
	if install_alloy in yes_list:
		AlloyInstaller.run_alloy_installer(installer_path=INSTALLER_PATH)
		alloy_installer = False
	elif  install_alloy in no_list:
		alloy_installer = False
	else:
		print("Input not accepted. Try again. \n")

while alloy_configurator:
	configure_alloy = input("\nDo you want to configure Alloy? [Y/N]: ").lower()
	if configure_alloy in yes_list:
		AlloyConfigurator.run_alloy_configurator(instance_name_regex=INSTANCE_NAME_REGEX, 
										   instance_location_regex=INSTANCE_LOCATION_REGEX,
										   output_config_path=OUTPUT_CONFIG_PATH,
										   template_config_path=TEMPLATE_CONFIG_PATH,
										   no_list=no_list,
										   yes_list=yes_list)
		alloy_configurator = False
	elif configure_alloy in no_list:
		alloy_configurator = False
	else:
		print("Input not accepted. Try again. \n")


choose_advanced_configuration = True
while choose_advanced_configuration:
	advanced_configuration = input("\nDo you want to perform advanced configuration? [Y/N]: ").lower()

	if advanced_configuration in yes_list:
		AdvancedConfiguration.advanced_setup(standalone=False)
		
		pass
	elif advanced_configuration in no_list:
		print("Press any key to exit...")
		msvcrt.getch()
	else:
		print("Input not accepted. Try again. \n")