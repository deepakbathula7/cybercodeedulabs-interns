from src.parser import parse_command


def test_parse_nmap():
    result = parse_command("nmap -A scanme.nmap.org")

    assert result["tool"] == "nmap"
    assert "-A" in result["flags"]
    assert "scanme.nmap.org" in result["targets"]


def test_parse_ssh():
    result = parse_command("ssh user@192.168.1.10")

    assert result["tool"] == "ssh"


def test_parse_hydra():
    result = parse_command("hydra -L users.txt")

    assert result["tool"] == "hydra"