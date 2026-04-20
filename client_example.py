import socket

HOST = "127.0.0.1"
PORT = 9090


def send_message(message: str) -> str:
    """发送消息并接收响应"""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
            client.connect((HOST, PORT))
            client.sendall((message + "\n").encode("utf-8"))
            
            # 循环接收直到没有数据
            chunks = []
            while True:
                chunk = client.recv(1024)
                if not chunk:
                    break
                chunks.append(chunk.decode("utf-8"))
            
            return "".join(chunks).strip()
    except ConnectionRefusedError:
        return "ERROR: 服务器未启动"
    except Exception as e:
        return f"ERROR: {e}"


if __name__ == "__main__":
    # 测试各种命令
    commands = ["PING", "ECHO Hello", "UPPER test", "ADD 5 3", "quit"]
    
    for cmd in commands:
        result = send_message(cmd)
        print(f"发送: {cmd} -> 响应: {result}")