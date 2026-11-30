def add(x,y):
    return x+y #리턴되는 값은 하나
#줄 띄워서 함수 구분
def sub(x,y):
    return x-y

def mul(x,y):
    return x*y

def div(x,y):
    if (y==0):
        return "0으로 나눌 수 없습니다."
    return x/y
#코드 처리 방법 : 일단 함수 받고 중간에 있는 연산 처리.
#오류에 대한 return문을 넣으면 오류 발생 시 리턴하고 종료. 최후의 리턴은 정상적인 값을 반환
#함수 만들고 정상적으로 만들어졌는지 확인할 수 있음 s=socket() if(s==null) return

class Calculator:
    """
    def __init__(self): #init : 초기화, 생성자 함수.  얘는 함수 안에 속성속성속성 있는데....
        self : 생성자의 속성을 정의함. 자기 자신이니까 사실상 칼큘이랑 같음 self.result=0 result가 0으로 초기화. result는 변수(속성)
    """
    def calculate(self, a, b, operator): #이렇게 써도 입력값이 self에 대입되지는 않음. 나중에 self.a=a같은 식으로 하면 대입해야함
        if operator == '+':
            return add(a,b)
        elif operator == '-':
            return sub(a,b)
        elif operator == '*':
            return mul(a,b)
        elif operator == '/':
            return div(a,b)
        else:
            raise ValueError("Invalid operation")