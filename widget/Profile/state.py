
from dataclasses import dataclass

@dataclass
class ProfileState:
    name: str = ""
    locale: str = ""
    email: str = ""
    age: int = 0

    # NOTE: @dataclass 의 가장 기본 기능으로 __init__ 자동 생성 ( 아래 내용을 선언해준다 보면 됨 )
    # def __init__(self, name, locale, email, age):
    #     self.name = name
    #     self.locale = locale
    #     self.email = email
    #     self.age = age

    # NOTE: 쉽게 출력할 수 있는 __repr__ 함수 자동 생성
    # NOTE: 부모에서 아래 내용 실행
    # profile = Profile("minseok", "inchoen", "cono", 30)
    # print(profile)
    # NOTE: 다음과 같이 출력됨 -> Profile(name="minseok", locale="inchoen", email="cono", age=30)