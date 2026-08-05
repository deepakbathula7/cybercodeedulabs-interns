from src.knowledge_base import get_command_info


def test_existing_command():
    result = get_command_info("nmap")
    assert result is not None


def test_non_existing_command():
    result = get_command_info("hydra")
    assert result is None