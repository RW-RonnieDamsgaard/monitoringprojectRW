from subprocess import run, CalledProcessError


def run_alloy_installer(installer_path):
	try:
		if not installer_path.exists():
			print(f"Installer not found: {installer_path}")
		print("Installing Alloy...")
		run([str(installer_path), "/S"], check=True)
		print("Alloy successfully installed!")
	except Exception as e:
		print(f"Unexpected error: {e}")
	except CalledProcessError as e:
		print(f"Installer failed with return code {e.returncode}: {e.output}")