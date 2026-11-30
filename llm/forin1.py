"""
text="HELLO"
for char in text:
    print(char)
    """
"""
keyword=["안녕","배송","환불","결제"]
for word in keyword:
    print(word)
"""

text="안녕하세요. 배송이 언제 되나요?"
keywords=["안녕","배송","환불","결제"]
for word in keywords:
    if word in text: #text 안에 word가 존재하면 출력하라
        print("검색된 단어:", word) #안에 존재하는 내용 출력 