from flask import Flask
from flask import request

app = Flask(__name__) #현재 자신(파일)의 이름
#localhost:8080

@app.route("/") # @는 데코레이트? 요청-헤드-바디 리턴 흐름에서 음.... 따로 검색해 ('/')는 path
def home():
    return "Hello, World!"
#localhost:8080/yourname

@app.route("/yourname") #함수명과 동일
def getname():
    return "my name is terminate!"

@app.route("/menu")
def getmenu():
    id=request.args.get("id") #아규먼트=파라메타. 파라메타는 그냥 문자열
    if id=="1": #큰따인거 헷갈리지 말고 숫자형 아니다
        item="짜장면"
    elif id=="2":
        item="짬뽕"
    elif id=="3":
        item="탕수육"
    else:
        item="메뉴없음"
    return f"주문하신 메뉴는 {item}입니다." #변수로써 사용할 문자열은 중괄호 씌워 사용.(f로 분류)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)
   # http://172.111.55.218:8080/menu?id=1 파라미터 뒤에 있으면 입력값