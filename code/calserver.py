from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
import json
# -------------------------
# 계산 함수
# -------------------------
def calculate(a, b, op):

    if op == "+":
        return a + b

    elif op == "-":
        return a - b

    elif op == "*":
        return a * b

    elif op == "/":
        if b == 0:
            return "0으로 나눌 수 없습니다."
        return a / b

    else:
        return "잘못된 연산자입니다."

# -------------------------
# 웹 요청 처리
# -------------------------
class MyHandler(BaseHTTPRequestHandler): #클래스 지정방법. 속성이랑 함수 잘 봐두기 

    def do_GET(self):

        # 메인 페이지
        if self.path == "/": #웹 서버 처리를 위한 클래스 핸들러. (파일 읽어와서 보내는 역할)

            with open("code/index.html", "rb") as f: #code/index.html : 화면 ui 역할
                html = f.read()

            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()

            self.wfile.write(html)

        # 계산 요청
        elif self.path.startswith("/calculate"):

            # 전달받은 데이터 추출
            query = urlparse(self.path).query
            data = parse_qs(query)

            a = float(data["a"][0])
            b = float(data["b"][0])
            op = data["op"][0]

            # 계산 함수 호출
            result = calculate(a, b, op)

            # JSON으로 변환
            response = json.dumps(
                {"result": result},
                ensure_ascii=False
            )

            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.end_headers()

            self.wfile.write(response.encode("utf-8"))
# -------------------------
# 서버 실행
# -------------------------
host = "0.0.0.0"
port = 8000

server = HTTPServer((host, port), MyHandler)

print("계산기 서버 실행")
print("http://127.0.0.1:8000")

server.serve_forever() #https서버 라이브러리 서버 실행.
#이 코드의 기능 1. 계산 기능 함수 2. 웹서버 처리를 위한 클래스핸들러 3.http서버 라이브러리 서버실행 def 함수명():  이 함수 기본형
#1, 2는 이미 정의되어있는 애들이고 그걸 가져와서 3(실행파일)에서 실행
# 데이터와 코드는 분리해서 만들어야 함