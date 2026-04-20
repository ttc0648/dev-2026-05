def handle_message(message: str) -> str:
    parts = message.strip().split()

    if not parts:
        return "ERROR empty message"

    command = parts[0].upper()

    if command == "PING":
        return "PONG"

    if command == "ECHO":
        if len(parts) > 1:
            return " ".join(parts[1:])
        return ""

    if command == "UPPER":
        if len(parts) > 1:
            return " ".join(parts[1:]).upper()
        return ""

    if command == "ADD":
        if len(parts) == 3:
            try:
                num1 = int(parts[1])
                num2 = int(parts[2])
                return str(num1 + num2)
            except ValueError:
                return "ERROR invalid arguments"  # 修改这里
        return "ERROR invalid arguments"  # 修改这里

    return "ERROR unknown command"