"""
validator.py

Validates user input before it is processed by the parser.
"""
def validate_command(command):
    """
    Validates the user input command.

    Args:
        command (str): The command entered by the user.

    Returns:
        tuple:
            (True, message) if the command is valid.
            (False, error_message) otherwise.
    """
    command = command.strip()
    if not command:
        return False, "Please enter a command."
    return True, "Valid command."