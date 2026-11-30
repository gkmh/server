#얘는 스크립트 언어... 위에 정의하면 안됨 (?)

def check(func):
    def wrapper():
        print("함수 시작")
        func() #여기서 hello랑 같이 호출됨
        print("함수 끝")
    return wrapper #이중 함수
#실행 결과는 시작-ㅎㅇ-끝

@check
def hello():
    print("ㅎㅇ")

hello() #같이 실행 func 자리에 hello가 들어가게 됨 (func에게 hello 함수의 주소? 를 전해줌. 이중 함수)

#일단 check의 대상인? 함수가 실행되고, func 자리에 hello가 낑기게 됨. (순서 배치 중요) 보안 처리할 때도 데코레이션 사용됨