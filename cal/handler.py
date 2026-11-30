from http.server import BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
import json
from calculator import Calculator

class CalculatorHandler(BaseHTTPRequestHandler):
    calc = Calculator()
    #필요로 하는 객체를 미리 생성(해놓을 수 있음. 전역 객체(변수).)
    #calculator = Calculator()#클래스와 함수 사이에 들어있음. 클래스 입장에서는 함수.속성 있는 것.
    #이 속성은 하부의 함수 어디에서든지 부르면 사용되어야 함
    def do_GET(self):
        # url을 분석, html파일 전송(파일리더 후 전송)
        # url을 해석, 계산처리를 위한 객체 생성

        # cal명령(path)는 화면을 띄우는 명령
        if self.path == "/" or self.path == "/cal": #localhost.8000/cal 링크로 들어가야 나옴 or 사용가능
            self.send_response(200) #상태 코드
            self.send_header('Content-Type', 'text/html') #보낼 헤더. 리스폰헤드리스폰헤드리스폰헤드리스폰헤드
            self.end_headers() #헤더의 끝이다 라고 주장
            with open('cal/index.html','rb')as file:
                self.wfile.write(file.read())
                #문자열을 리턴함. 근데 index 문서에 대한

        elif self.path.startswith("/calculate"): #URI
            # 전달받은 데이터 추출
            query = urlparse(self.path).query #빨간 점 : 브레이크 포인트. 여기서부터 내가 확인하겠다
            data = parse_qs(query)
            #localhost:8000/calculate?a=10&b=20&op=+->=%2B 이 주소를 호출할 수 있는 웹 페이지가 열려있어야 함
            # + : %2B, - : %2D, * %2A, / %2F
            a = float(data["a"][0])
            b = float(data["b"][0])
            op = data["op"][0]
            #result = a + b #식 쓸때 수랑 부호 띄어쓰기
            result=self.calc.calculate(a,b,op)

            senddata=f'{{\"a\":\"{a}\",\"b\":\"{b}\",\"op\":\"{op}\",\"result\":\"{result}\"}}'
            # localhost:8000/(여까진 url)calculate?(여까지는 path)a=10&b=20&op='+'(query) 와 같은 코드임 웹상에서는 calculate(10,20,"+")식으로 보낼수 없잖아
            # 파라미터는 입력값
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.end_headers()
            #얘는 결과를 담는 json 형태의 문자열

            self.wfile.write(senddata.encode("utf-8")) #\" 처럼 입력하면 " 자체가 출력됨
        elif self.path == "/fetch": #localhost.8000/cal 링크로 들어가야 나옴
                    self.send_response(200) #상태 코드
                    self.send_header('Content-Type', 'text/html') #보낼 헤더. 리스폰헤드리스폰헤드리스폰헤드리스폰헤드
                    self.end_headers() #헤더의 끝이다 라고 주장
                    with open('cal/fetch.html','rb')as file:
                        self.wfile.write(file.read())     
        elif self.path == "/fetch2": #localhost.8000/cal 링크로 들어가야 나옴
                            self.send_response(200) #상태 코드
                            self.send_header('Content-Type', 'text/html') #보낼 헤더. 리스폰헤드리스폰헤드리스폰헤드리스폰헤드
                            self.end_headers() #헤더의 끝이다 라고 주장
                            with open('cal/fetch2.html','rb')as file:
                                self.wfile.write(file.read())   
        elif self.path == "/mycal": #localhost.8000/cal 링크로 들어가야 나옴
                                    self.send_response(200) #상태 코드
                                    self.send_header('Content-Type', 'text/html') #보낼 헤더. 리스폰헤드리스폰헤드리스폰헤드리스폰헤드
                                    self.end_headers() #헤더의 끝이다 라고 주장
                                    with open('cal/mycal.html','rb')as file:
                                        self.wfile.write(file.read())                           
        elif self.path.startswith("/myintro"):
                    senddata=json.dumps({
                            "name":"홍길동",
                            "age":20,
                            "address":"서울시 강남구",
                            "intro":"function(){return `저는 ${this.name}입니다. 나이는 ${this.age}살이고, 주소는 ${this.address}입니다.`;}"
                            })
                    self.send_response(200)
                    self.send_header("Content-Type", "application/json; charset=utf-8")
                    self.end_headers()  
                    self.wfile.write(senddata.encode("utf-8"))
        else:
            print("잘못된 요청입니다.")