import sys
from pathlib import Path

def get_base_path():
	if hasattr(sys, "_MEIPASS"):
		return Path(sys._MEIPASS)
	return Path(__file__).parent.parent