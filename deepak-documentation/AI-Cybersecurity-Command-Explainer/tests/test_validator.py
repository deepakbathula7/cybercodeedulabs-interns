from src.validator import validate_command


def test_empty_command():
    valid, _ = validate_command("")
    assert valid is False


def test_valid_command():
    valid, _ = validate_command("nmap -A scanme.nmap.org")
    assert valid is True


def test_spaces_only():
    valid, _ = validate_command("   ")
    assert valid is False