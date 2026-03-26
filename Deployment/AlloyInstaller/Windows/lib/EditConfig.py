def read_config(filepath):
    """Read config file"""
    with open(filepath, 'r', encoding="utf-8") as f:
        return f.read()

def write_config(filepath, content):
    """Write config file"""
    with open(filepath, 'w', encoding="utf-8") as f:
        f.write(content)