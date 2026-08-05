"""
parser.py

Parses cybersecurity command-line input into structured components,
including the command, flags, and targets.
"""

from typing import Dict, List


def parse_command(command: str) -> Dict[str, List[str] | str]:
    """
    Parse a cybersecurity command into structured components.

    Returns:
        {
            "tool": str,
            "flags": list,
            "targets": list
        }
    """

    parts = command.strip().split()

    tool = parts[0]

    flags = []
    targets = []

    for part in parts[1:]:

        if part.startswith("-"):
            flags.append(part)

        else:
            targets.append(part)

    return {
        "tool": tool,
        "flags": flags,
        "targets": targets
    }