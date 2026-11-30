from http.server import HTTPServer
from handler import Handler
server = HTTPServer(("0.0.0.0", 8000), Handler)
server.serve_forever()

#메소드 테스트 코드
#curl -X GET http://localhost:8000
#curl -X POST http://localhost:8000
#관련 프로그램 : postman, thunder