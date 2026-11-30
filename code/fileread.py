with open("code/my.html","r")as f: #as f는 별명 지정. f=open("my.html")혹시 cp949 오류 뜨면 r 뒤에 encoding='utf-8' 추가
    content=f.read()
    
print(content) #myhtml에 있는 내용을 출력함