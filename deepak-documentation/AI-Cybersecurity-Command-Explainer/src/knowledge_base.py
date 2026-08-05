"""
knowledge_base.py

Loads cybersecurity command information from the local JSON knowledge base.
"""

import json


def load_commands():

    with open("data/commands.json", "r") as file:
        return json.load(file)


COMMANDS = load_commands()


def get_command_info(tool):

    return COMMANDS.get(tool)