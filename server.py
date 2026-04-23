import socket
from protocol import handle_message

HOST = "127.0.0.1"
PORT = 9090

def start_server():
    """启动TCP服务器"""
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server_socket.bind((HOST, PORT))
    server_socket.listen(5)
    print(f"服务器已启动，监听 {HOST}:{PORT}")
    
    while True:
        client_socket, addr = server_socket.accept()
        print(f"客户端连接: {addr}")
        
        try:
            # 接收客户端消息
            data = client_socket.recv(1024).decode('utf-8').strip()
            if data:
                # 关键：使用 protocol.py 中的 handle_message
                response = handle_message(data)
                client_socket.sendall(response.encode('utf-8'))
                print(f"请求: {data} -> 响应: {response}")
            else:
                print("收到空消息")
        except Exception as e:
            print(f"处理错误: {e}")
        finally:
            client_socket.close()

if __name__ == "__main__":
    start_server()