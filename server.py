import socket
import threading
import webbrowser
from datetime import datetime
def auto_reply(message):
	message=message.lower()
	if "bye" in message:
		return "Goodbye! Have a nice day 😊"
	if "time" in message:
		return f"The current time is {datetime.now().strftime('%I %M %p')}"
	if "browser" in message or "search" in message or "open" in message:
		keywords=["search" , "browser" , "about" , " for" , "on" , "open" , " google"]
		search_query=message
		for word in keywords:
			search_query=search_query.replace(word,"")
		search_query=search_query.strip()
		if not search_query:
			return "please tell me what to search for"
		url = f"https://www.google.com/search?q={search_query}"
		webbrowser.open(url)
		return f"Opening browser ad sarching for '{search_query}'"
	greetings={
		"hi":"Hi!",
		"hello":"Hello",
		"hey":"Hey there!",
		"how are you":"I'm good, thank you!",
		"what's up":"All good! How about you?"
		}
	for key in greetings:
		if key in message:
			return greetings[key]
	return "Sorry! I can't reply"
def handle_client(client_socket,address):
	print(f"New connection from {address}")
	while True:
		try:
			message=client_socket.recv(1024).decode()
			if not message.strip():
				continue
			print(f"Client:{message}")
			reply=auto_reply(message)
			client_socket.send(reply.encode())
			if message.lower().strip() == "bye":
				print(f"Chat ended with {address}")
				break
		except Exception as e:
			print(f"Error with {address} : {e}")
			break
	print(f"connection with {address} closed")
	client_socket.close()
def start_server():
	server=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
	server.bind(('localhost',5560))
	server.listen(5)
	print("server is listening on port 5560..")
	while True:
		client_socket,addr=server.accept()
		threading.Thread(target=handle_client,args =(client_socket, addr), 		daemon=True).start()
if __name__  == "__main__":
	start_server()
























