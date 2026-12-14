import socket


#1. 创建客户端套接字对象
tcp_client=socket.socket(socket.AF_INET,socket.SOCK_STREAM) # .AF_INET 表示ipv4协议 .SOCK_STREAM 表示tcp协议

# 2.和服务端套接字建立连接
tcp_client.connect(('192.168.88.1',8080)) # 元组形式传入参数,第一个参数是ip地址,第二个参数是端口号
# 3. 发送数据
tcp_client.send('hello,are you ok?'.encode('utf-8')) # 发送数据必须编码成字节串
# 4. 接收数据,recv会进行一个阻塞等待数据的到来
recv_data=tcp_client.recv(1024) # 接收数据,1024表示接收数据的最大字节数
print(recv_data.decode('utf-8')) # 解码
# 5. 关闭套接字
tcp_client.close()

