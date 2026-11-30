import socket
from http.server import HTTPServer, SimpleHTTPRequestHandler

hostname = socket.gethostname()
print("호스트 이름", hostname)

ip = socket.gethostbyname(hostname)
print("IP 주소", ip)

server = HTTPServer(("0.0.0.0", 8080), SimpleHTTPRequestHandler)

print("서버 실행 중: http://localhost:8080")

server.serve_forever()
#가장 기초가 되는 코드