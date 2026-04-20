import socket

# 如果 protocol.py 不存在，临时定义处理函数
def handle_message(message: str) -> str:
    """处理客户端消息"""
    msg_lower = message.lower()
    if msg_lower == "ping":
        return "pong"
    elif msg_lower == "hello":
        return "world"
    elif msg_lower == "quit":
        return "bye"
    else:
        return f"收到: {message}"

HOST = "127.0.0.1"
PORT = 9090

def run_server(host: str = HOST, port: int = PORT) -> None:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind((host, port))
        server.listen()
        print(f"Server listening on {host}:{port}")

        while True:
            conn, addr = server.accept()
            print(f"客户端连接: {addr}")
            with conn:
                data = conn.recv(1024)
                if not data:
                    continue
                message = data.decode("utf-8").strip()
                print(f"收到: {message}")
                response = handle_message(message)
                print(f"发送: {response}")
                conn.sendall((response + "\n").encode("utf-8"))
            print(f"客户端断开: {addr}")

if __name__ == "__main__":
    run_server()