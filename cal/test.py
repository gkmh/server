#함수와 클래스를 정의한 후 테스트 진행
from calculator import Calculator, add, sub, mul, div #cal(폴더).calculator(파일) 로부터 Calculator를 import참조 하겠다
#근데 어차피 같은 위치(폴더)에 있으니까 cal. 생략. 다른 폴더에 있으면 그 주소까지 붙히고
#함수 테스트
print(add(10,10))
print(sub(20,10))
print(mul(10,20))
print(div(20,10))

#클래스 테스트
calc=Calculator() #변수명이 폴더명(cal)이랑 중복되면 안돼서 calc라고 한거임.
print(calc.calculate(10,20,'+')) #this, a, b 대신 a, b, op 값이 들어가있음
print(calc.calculate(20,10,'-'))
print(calc.calculate(10,20,'*'))
print(calc.calculate(20,10,'/'))