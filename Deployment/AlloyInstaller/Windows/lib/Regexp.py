import re

def check_input(input, expression):
	return True if re.fullmatch(expression, input) else False



def extract_value(content, pattern):
    """Find value in config based on regex"""
    match = re.search(pattern, content)
    return match.group(1) if match else None

def get_current_config(content):
    """get current values from config"""
    config = {
        'instance': extract_value(content, r'target_label\s*=\s*"instance"\s+replacement\s*=\s*"([^"]+)"'),
        'location': extract_value(content, r'target_label\s*=\s*"location"\s+replacement\s*=\s*"([^"]+)"'),
        'contact': extract_value(content, r'target_label\s*=\s*"contact"\s+replacement\s*=\s*"([^"]+)"'),
        'servertype': extract_value(content, r'target_label\s*=\s*"servertype"\s+replacement\s*=\s*"([^"]+)"'),
    }
    return config