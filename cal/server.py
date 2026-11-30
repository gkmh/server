from http.server import HTTPServer
from handler import Handler
server = HTTPServer(('0.0.0.0',8000),Handler)
server.serve_forever()

#HTTPServer(('localhost',8000), CalculatorHandler) 라는 객체에 .serve_forever()라는 변수를 불러오는 식으로 1줄로 작성도 가능