import socket
client = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
try:
	client.connect(('localhost',5560))
	print("Connection to server")
except Exception as e:
	print(f"Connection failed: {e}")
	exit()
while True:
	try:
		message=input("you: ")
		if not message.strip():
			continue
		client.send(message.encode())
		reply=client.recv(1024).decode()
		print(f"Server:{reply}")
		if message.lower()=="bye":
			print("Chat ended. Connection closed.")
			client.close()
			exit()
	except Exception as e:
		print(f"Ero: {e}")
		break