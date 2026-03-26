import os.path
from os import system as os_system
from msvcrt import getch
import re
from lib import Regexp, EditConfig, AlloyServiceCommands, InstanceTypes
from subprocess import run as subprocess_run
from time import sleep

yes_list = ["y", "yes"]
no_list = ["n", "no"]

CONFIG_FILE_PATH = r'C:\Program Files\GrafanaLabs\Alloy\configs\MES.alloy'

def exit(standalone):
    if standalone:
        print("Press any key to exit...")
        getch()
    else:
        print("Exiting configurator...")
        sleep(1)

def clear_console():
    os_system('cls' if os.name == 'nt' else 'clear')



def advanced_setup(standalone=True):
    clear_console()
    # Check if MES.alloy exists
    if os.path.isfile(CONFIG_FILE_PATH):
        option_select = True

        while option_select:
        
            print("""Alloy configurator

1.  Restart Alloy
2.  Change instance name
3.  Change instance location
4.  Change isntance type
5.  Change local contact person

0.  Exit configurator""")
            check_input = input("\nSelect option [0-5]: ")

            if check_input == "1":
                AlloyServiceCommands.restart_alloy()
                sleep(2)
                clear_console()
            elif check_input == "2":
                change_instance_name()
            elif check_input == "3":
                change_instance_location()
            elif check_input == "4":
                change_instance_type()
            elif check_input == "5":
                change_local_contact()
            
            elif check_input == "0":
                option_select = False
                exit(standalone)
            else:
                print("\nInput not accepted. Try again.")




def change_instance_name():
    clear_console()
    print("Change instance name\n")
    name_changing = True
    while name_changing:
        current_instance_name = Regexp.get_current_config(EditConfig.read_config(CONFIG_FILE_PATH))["instance"]
        change = input(f"Current instance name: {current_instance_name}\nDo you want to change the instance name? [Y/N]: ")
        if change in yes_list:
            new_instance_name_allowed = False
            content = EditConfig.read_config(CONFIG_FILE_PATH)
            while not new_instance_name_allowed:
                new_instance_name = input("\nNew instance name: ").upper()
                if Regexp.check_input(new_instance_name, r"^[A-Za-z0-9-]{3,30}$"):
                    new_instance_name_allowed = True
                    name_changing = False
                    content = content.replace(current_instance_name, new_instance_name)
                    EditConfig.write_config(CONFIG_FILE_PATH, content)
                    print(f"\nInstance name changed successfully!\nNew instance name: {new_instance_name}")
                    sleep(2)
                    clear_console()
                else:
                    print("Instance name not accepted. \nThe instance name must contain between 3 and 30 characters (letters, numbers, or hyphens). \nHyphens are the only symbol allowed. Please try again.")

        
        elif change in no_list:
            clear_console()
            name_changing = False
            return
        else:
            print("\nInput not acceptd. Try again.")

def change_instance_location():
    clear_console()
    print("Change instance location\n")
    location_changing = True
    while location_changing:
        current_instance_location = Regexp.get_current_config(EditConfig.read_config(CONFIG_FILE_PATH))["location"]
        change = input(f"Current instance location: {current_instance_location}\nDo you want to change the instance location? [Y/N]: ")
        if change in yes_list:
            new_instance_location_allowed = False
            content = EditConfig.read_config(CONFIG_FILE_PATH)
            while not new_instance_location_allowed:
                new_instance_location = input("\nNew instance location: ").upper()
                if Regexp.check_input(new_instance_location, r"^[A-Za-z]{3}$"):
                    new_instance_location_allowed = True
                    location_changing = False
                    content = content.replace(current_instance_location, new_instance_location)
                    EditConfig.write_config(CONFIG_FILE_PATH, content)
                    print(f"\nInstance location changed successfully!\nNew instance name: {new_instance_location}")
                    sleep(2)
                    clear_console()
                    return
                else:
                    print("\nInstance location not accepted. \nThe instance name must contain exactly 3 letters. \nOnly letters are allowed. Please try again.")

        
        elif change in no_list:
            clear_console()
            location_changing = False
            return
        else:
            print("\nInput not acceptd. Try again.")

def change_instance_type():
    clear_console()
    print("Change instance type\n")
    
    instance_type_changing = True
    while instance_type_changing:
        current_instance_type = Regexp.get_current_config(EditConfig.read_config(CONFIG_FILE_PATH))["servertype"]
        if current_instance_type not in InstanceTypes.instance_types.values():
            user_choice = input(f"No instance type detected.\nDo you want to add an instance type? [Y/N]: ")
        elif current_instance_type in InstanceTypes.instance_types.values():
            user_choice = input(f"Current instance type: {current_instance_type}\nDo you want to change the instance type? [Y/N]: ")
        if user_choice in yes_list:
            user_wants_to_change_instance_type = True
            print("\n", end="")
            print("0: Abort\n")
            key_list = []
            for key, value in InstanceTypes.instance_types.items():
                print(f"{key}: {value}")
                key_list.append(str(key))


            while user_wants_to_change_instance_type:
                ## Choose instannace type from dict
                print("\n", end="")
                instance_type_choice = input(f"Select instance type [0-{len(InstanceTypes.instance_types)}]: ")
                if instance_type_choice in key_list:
                    new_instance_type = InstanceTypes.instance_types[instance_type_choice]
                    content = EditConfig.read_config(CONFIG_FILE_PATH)
                    content = content.replace(current_instance_type, new_instance_type)
                    EditConfig.write_config(CONFIG_FILE_PATH, content)
                    print(f"\n  Instance type changed successfully!\nNew instance type: {new_instance_type}")
                    user_wants_to_change_instance_type = False
                    instance_type_changing = False
                    sleep(2)
                    clear_console()
                    return
                elif instance_type_choice == "0":
                    clear_console()
                    return
                else:
                    print("\nInput not accepted. Try again.")
                    
        elif user_choice in no_list:
            print("\n")
            instance_type_changing = False
            clear_console()
            return
        else:
            print("\nInput not accepted. Try again.")




def change_local_contact():
    clear_console()
    print("Change local contact person\n")
    contact_changing = True
    while contact_changing:
        current_local_contact = Regexp.get_current_config(EditConfig.read_config(CONFIG_FILE_PATH))["contact"]
        change = input(f"Current local contact person: {current_local_contact}\nDo you want to change the local contact person? [Y/N]: ")
        if change in yes_list:
            new_local_contact_allowed = False
            content = EditConfig.read_config(CONFIG_FILE_PATH)
            while not new_local_contact_allowed:
                new_local_contact = input("\nNew local contact person: ").title()
                if Regexp.check_input(new_local_contact, r"^[^\W\d_]+(?:['-][^\W\d_]+)*(?: [^\W\d_]+(?:['-][^\W\d_]+)*)+$"): #allow various different names
                    new_local_contact_allowed = True
                    contact_changing = False
                    content = content.replace(current_local_contact, new_local_contact)
                    EditConfig.write_config(CONFIG_FILE_PATH, content)
                    print(f"\nLocal contact person changed successfully!\nNew local contact person: {new_local_contact}")
                    sleep(2)
                    clear_console()
                    return
                else:
                    print("\nName not allowed.\nThe name must contain at least a first name and last name, and can only include letters, spaces, hyphens (-), or apostrophes (').\nPlease try again.")

        
        elif change in no_list:
            clear_console()
            location_changing = False
            return
        else:
            print("\nInput not acceptd. Try again.")

if __name__ == "__main__":
    advanced_setup(standalone=True)
    