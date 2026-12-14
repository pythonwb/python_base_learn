import socket
from concurrent.futures import ThreadPoolExecutor

# 1.创建服务端套接字对象
tcp_server_socket =socket.socket(socket.AF_INET,socket.SOCK_STREAM)
# 设置端口复用
tcp_server_socket.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,True)
# 2.绑定IP地址和端口号
tcp_server_socket.bind(('192.168.1.104',8888)) # Ip地址和端口号,
# 如果bind中的参数第一个IP地址元素设置为空:" "则表示为本地IP地址
# 3.设置监听
tcp_server_socket.listen(128) # 128表示服务端等待排队连接的最大数量
def server_client_mult(tcp_server_socket):
    """
    处理客户端请求数据
    :param tcp_server_socket:
    :return:
    """
    conn_socket, ip_port = tcp_server_socket.accept()
    print("客户端地址和端口号:\n", ip_port)
    # 5.接收数据
    recv_data = conn_socket.recv(1024)
    print('接收的数据内容为:', recv_data.decode('utf-8'))
    # 6.发送数据
    conn_socket.send(('I have receive your message'.encode('utf-8')))
    # 7.关闭套接字
    conn_socket.close()
# 4.等待接受客户端的连接请求,accept 阻塞等待,返回一个用于和客户端通信的socket和客户端的地址
# 使用循环接收客户端请求
with ThreadPoolExecutor(max_workers=11) as e:
    while True:
        e.submit(server_client_mult, tcp_server_socket)


tcp_server_socket.close()