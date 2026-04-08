import re

def find_numeric_usernames(username_list):
    """Filter numeric usernames from existing list"""
    numeric_pattern = re.compile(r'^[0-9]+$')
    return [username for username in username_list if numeric_pattern.match(username)]

# Example usage
usernames = ['123456', 'user123', 'abc123', '987654321', 'john_doe']
numeric_only = find_numeric_usernames(usernames)
print("Numeric accounts:", numeric_only)