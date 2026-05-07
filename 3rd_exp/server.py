import socket

Server_ip = "127.0.0.1"
Server_host = 8002
FORMAT = "utf-8"

SS = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

SS.bind((Server_ip, Server_host))

SS.listen(5)

print("Server waiting for connection...")

s1, addr = SS.accept()

print("Connected to:", addr)

filename = s1.recv(1024).decode(FORMAT)

print("Filename:", filename)

s1.send("Filename received".encode(FORMAT))

file = open(filename, "w")

data = s1.recv(1024).decode(FORMAT)

print("Data received")

s1.send("Data received".encode(FORMAT))

file.write(data)

file.close()

s1.close()
SS.close()