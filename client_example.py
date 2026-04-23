import socket

HOST = "127.0.0.1"
PORT = 9090

def send_message(message: str) -> str:
    """发送消息并接收响应"""
    if not message.strip():
        return "ERROR: 空消息"
    
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
            client.settimeout(5)  # 设置超时
            client.connect((HOST, PORT))
            
            # 确保消息以换行符结尾
            if not message.endswith('\n'):
                message += '\n'
            client.sendall(message.encode('utf-8'))
            
            # 接收响应
            response = client.recv(1024).decode('utf-8').strip()
            return response
            
    except ConnectionRefusedError:
        return "ERROR: 服务器未启动，请先运行 python server.py"
    except socket.timeout:
        return "ERROR: 连接超时"
    except Exception as e:
        return f"ERROR: {e}"

if __name__ == "__main__":
    # 测试各种命令
    test_commands = [
        "PING",
        "ECHO Hello",
        "ECHO Hello World",
        "UPPER test",
        "UPPER hello world",
        "ADD 5 3",
        "ADD 100 200",
        "ADD -10 5",
        "ECHO",
        "UNKNOWN",
        "ADD 2",
        "ADD a b",
        "  PING  ",
        "ECHO   multiple   spaces",
    ]
    
    print("=" * 50)
    print("TCP协议服务器测试")
    print("=" * 50)
    
    for cmd in test_commands:
        result = send_message(cmd)
        print(f"发送: {cmd:30} -> 响应: {result}")
    
    print("=" * 50)