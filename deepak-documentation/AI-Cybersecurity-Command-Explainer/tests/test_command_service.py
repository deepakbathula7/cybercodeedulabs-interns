from src.command_service import get_command_explanation


def test_local_command():

    parsed = {
        "tool": "nmap",
        "flags": [],
        "targets": []
    }

    result = get_command_explanation(parsed)

    assert result["source"] == "Local Knowledge Base"