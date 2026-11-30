from http.server import HTTPServer, BaseHTTPRequestHandler

class MyHandler(BaseHTTPRequestHandler): 
    def do_GET(self): 
        
        with open("code/my.html","r")as f:
            content=f.read()

        content_bytes=content.encode('utf-8')

        response =(
            b"HTTP/1.1 200 OK\r\n" #HTTP 프로토콜, 1.1 버전. \n=줄 바꾸기 \r=리턴(맨 앞자리로)
            + b"Content-type: text/html; charset=utf-8\r\n"
            + f"Content-Length: {len(content_bytes)}\r\n".encode()
            + b"Connection: close\r\n\r\n" #마지막 줄에는 구분기호 2세트(여기까지가 헤드다. 문단 구분)
            + content_bytes
        )#얘는 튜플(데이터 불변) b는 바이트
        #헤더에는 응답사항에 대한 정보가 담겨있음
        #응답사항+헤더+정보  를 규격화한 것.
        self.wfile.write(response)

        #self.send_response(200)
        #self.send_header('Content-type','text/html')
        #self.send_header('Content-length',str(len(content_bytes)))
        #self.end_headers()
        
        #self.wfile.write(b'Hello, World!')
        #self.wfile.write(content_bytes) #content 내용을 utf-8로 바꿔 가져오기 이러면 html 문서가 출력됨(f12로 확인)
        # 여기는 body 부분. body 내용이 화면에 출력되는 애들임

HTTPServer = HTTPServer(("0.0.0.0", 8080), MyHandler) 
HTTPServer.serve_forever()