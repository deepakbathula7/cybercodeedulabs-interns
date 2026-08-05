"""
command_service.py

Coordinates retrieval of command explanations from either the
local knowledge base or Gemini AI.
"""
from src.knowledge_base import get_command_info
from src.ai_engine import explain_command

def get_command_explanation(parsed_command):

    tool = parsed_command["tool"]

    info = get_command_info(tool)

    if info:

        return {
            "source": "Local Knowledge Base",
            "data": info
        }

    command = " ".join(
        [parsed_command["tool"]]
        + parsed_command["flags"]
        + parsed_command["targets"]
    )

    return {
        "source": "Gemini AI",
        "data": explain_command(command)
    }