from http.server import HTTPServer, BaseHTTPRequestHandler

class MyHandler(BaseHTTPRequestHandler): #상속이 있을 때
    def do_GET(self): #함수 정의 시작 시 tab 필수. 얘는 메소드
        #이제 파일로 불러오는 코드 작성(함수에 직접 입력-> 변수 입력(그래도 코드가 길어져서 지저분함)-> 파일로 불러오기) 그럼 파일을 어떻게 메모리에 넣을래
        with open("code/my.html","r")as f: #as f는 별명 지정. f=open("my.html")혹시 cp949 오류 뜨면 r 뒤에 encoding='utf-8' 추가
            content=f.read()

            content_bytes=content.encode('utf-8')

        #content="<html><head></head><body><h1>Hello, World!</h1></body></html>" #얘는 변수니까 지금 메모리에 저장되어있음
        self.send_response(200) #200-잘 받았다는 상태
        self.send_header('Content-type','text/html')
        self.send_header('Content-length',str(len(content_bytes)))
        self.end_headers() #</header>
        # 이 3줄은 헤더 부분
        #self.wfile.write(b'Hello, World!')
        self.wfile.write(content_bytes) #content 내용을 utf-8로 바꿔 가져오기 이러면 html 문서가 출력됨(f12로 확인)
        # 여기는 body 부분. body 내용이 화면에 출력되는 애들임

HTTPServer = HTTPServer(("0.0.0.0", 8080), MyHandler) #왼쪽 주소를 입력하면 오른쪽 놈을 찾아옴

HTTPServer.serve_forever()