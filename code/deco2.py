def check(name):
    def decorator(func): #이번엔 데코 안에 전달자가 있으니까 한 겹 더
        def wrapper():
            print(f"{name}이가 함수를 호출합니다.") #상태 코드/ 헤더 설정까지 실행
            func() #바디 부분 실행
            print("함수 끝")
        return wrapper 
    return decorator

@check("홍길동") #전달자가 있는 데코레이터. check 내부에 적는 내용은 다 name으로 대명하나....?
def hello():
    print("ㅎㅇ")

hello()
#포멧까지 동원해서 겹겹으로 만든 경우