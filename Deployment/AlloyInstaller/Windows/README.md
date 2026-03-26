### Windows Installer Details

The Windows installer performs the following steps automatically:

- Runs Alloy installer in **silent mode**
- Generates a configuration file based on user input (instance name and location)
- Writes configuration to:
  - `C:\Program Files\GrafanaLabs\Alloy\configs\`
- Updates Alloy service configuration in the Windows Registry:
  - `HKLM\SOFTWARE\GrafanaLabs\Alloy`
- Restarts the Alloy service to apply changes

The installer requires administrative privileges and will prompt for elevation on launch.

## Usage

1. Download the latest release from the [Releases] section
2. Run `AlloySetup.exe`
3. Accept the UAC prompt or start the application with admistrative rights
4. Follow the on-screen instructions:
   - Choose whether to install Alloy
   - Enter instance name and location
5. The installer will automatically configure and start Alloy
6. (Optional) you can select if you want to access advanced configuration. In here you can:
- Edit the hostname
- Edit the location
- edit the systemtype
- edit local contact person
- restart ALloy-service.
> Note: these options are not used for anything yet, but will be implementes in Grafana in the future.
