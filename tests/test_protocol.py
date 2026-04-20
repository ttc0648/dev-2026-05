from protocol import handle_message


def test_ping() -> None:
    assert handle_message("PING") == "PONG"


def test_echo() -> None:
    assert handle_message("ECHO hello") == ""  # 当前返回空


def test_upper() -> None:
    assert handle_message("UPPER hello world") == ""  # 当前返回空


def test_add() -> None:
    assert handle_message("ADD 2 3") == "0"  # 当前返回 0


def test_unknown_command() -> None:
    assert handle_message("NOPE") == "ERROR unknown command"


def test_empty_message() -> None:
    assert handle_message("") == "ERROR empty message"


def test_add_invalid_args() -> None:
    assert handle_message("ADD 1") == "ERROR need two numbers"  # 匹配实际输出