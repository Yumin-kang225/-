import numpy as np

# print("HEllo")
# print("hello world")
# #print(10)
# #print('풍선')
# #print(3>5)

# #강아지
# animal="강아지"
# name="리버"
# age= 6
# hobby="eating snacks"
# is_adult = age >=3
 
# print("우리집 "+ animal+ "의 이름은 "+ name + "입니다.")
# print(name + "는 " + str(age) + "살이며, " "he likes "+ hobby)
# print(name+ "는 어른일까요? " + str(is_adult))


# # 연산자, 간단한 수식, 숫자처리 함수
# print(1+3)
# print(5/2)
# print(4*4)

# print(2**3) #**은 지수를 뜻한 2의 3승
# print(5%3) #5를 3으로 나눈 나머지
# print(5//3) #5를 3으로 나눈 몫

# print(10>3)
# print(4>=7)

# print(3==3) #두 숫자가 같은지 확인하는 것
# print(4==2)
# print(3+4==7)

# print(1!=3)
# print(not(1!=3))

# print((3>0) and (3<5))
# print((3>0) & (3<5))
# print((3>0) or (3<5))
# print((3>0) or (3>5)) #둘중에 하나라도 참이니까 True가 나옴

# print(3<5<7)
# print(3<4<2)

# #문자열(string) & 문자열 처리
# python ="python is Amazing"

# print(python.lower()) #문자열을 전부 소문자로 바꾸는 기능
# print(python.upper()) #문자열을 전부 대문자로 바꾸는 기능
# print(python[0].isupper()) #python의 0번째(즉 첫번째) 글자가 upper인가?
# print(len(python))#글자 수
# print(python.replace("python", "리버"))

# index=python.index("n")
# print(index) #n이 몇번째에 오는지(근데 0부터 시작 주의)
# index = python.index("n", index+1) #index가 5였으니까 index+1=6, 즉 6번째 글자부터 시작해서 n을 찾아줘
# print(index)

# print(python.find("n"))
# print(python.find("Java")) #python에 원하는 값이 없으면 -1을 출력한다
# print(python.count("n")) #n이 총 몇번 나옴?

# subway=[10, 20, 30]
# print(subway)

# subway=["유재석", "조세호", "박명수"]
# print(subway.index("조세호"))
# #조세호는 몇 번째 칸에 타고 있는가??

# subway.append("하하")
# print(subway) #하하를 맨 뒤에 붙여넣기

# subway.insert(1, "정형돈")
# print(subway)

# print(subway.pop(2)) #인덱스 2번에 있는 값을 꺼내서 반환하고, 동시에 리스트에서는 삭제하는 함수

# cabinet={3:"유재석", 100:"김태호"}
# print(cabinet[3])
# print(cabinet[100])

# print(cabinet.get(3))
# print(cabinet[5])
# print("hi")

# my_set={1,2,3,3,3}
# print(my_set)

# java={"유재석", "김태호", "양세형"}
# python=set(["유재석", "박명수"])

# #교집합 (java와 python모두를 할 수 있는 개발자)
# print(java&python)
# print(java.intersection(python))

# #합집합 (java를 할 수 있거나 python을 할 수 있는 개발자)4
# print(java |python)
# print(java.union(python))

# #차집합( java는 할 수 있는데 python은 할 줄 모르는 개발자)
# print(java-python)
# print(java.difference(python))

# #교육받아서 python 할 줄 아는 사람이 늘어남
# python.add("김태호")
# print(python)

# #java를 까먹은 사람
# java.remove("김태호")
# print(java)

# #자료 구조의 변경 #커피숍
# menu={"커피", "우유", "주스"}
# print(menu, type(menu))

# menu=list(menu)
# print(menu, type(menu))

# menu=tuple(menu)
# print(menu, type(menu))

# menu=set(menu)
# print(menu, type(menu))

# #IF문 사용하기
# temp=int(input("기온은 어때요?"))
# if 30 <= temp:
#     print("너무 더워요. 나가지 마세요")
# elif 10 <= temp<30:
#     print("괜찮은 날씨에요")
# elif 0 <= temp <10:
#     print("외투를 챙기세요")
# else:
#     print("너무 추워요. 나가지 마세요")



# print("대기번호 : 1")
# print("대기번호 : 2")
# print("대기번호 : 3")
# print("대기번호 : 4")

# for waiting_no in[1,2,3,4]:
#     print("대기번호 : {0}".format(waiting_no)) #여기서 {0}은 빈칸이랑 비슷한 역할임

# for waiting_no in range(1,6): #1부터 6미만까지
#     print("대기번호 : {0}".format(waiting_no))

# starbucks = ["아이언맨", "토르", "아이엠 그루트"]
# for customer in starbucks: 
#     print("{0}, 커피가 준비되었습니다.".format(customer))


# customer="토르"
# person="unknown"

# while person != customer: #person이 customer와 같을 때까지 계속 반복한다.
#     print("{0}, 커피가 준비되었습니다".format(customer))
#     person=input("이름이 어떻게 되세요?")

# def open_account():
#     print("새로운 계좌가 생성되었습니다")

# open_account()
# def deposit(balance, money): #입금
#     print("입금이 완료되었습니다. 잔액은 {0}원입니다.".format(balance+money))
#     return balance + money
# def withdraw(balance, money): #출금
#     if balance >=money: #잔액이 출금보다 많으면
#         print("출금이 완료되었습니다. 잔액은 {0}입니다.".format(balance-money))
#         return balance - money
#     else:
#         print("출금이 완료되지 않았습니다. 잔액은 {0}입니다.".format(balance))
#         return balance

# def withdraw_night(balance, money): #저녁에 출금
#     commission =100 #수수료 100원
#     if balance >= money + commission: #잔액이 출금 + 수수료보다 많으면
#         print("출금이 완료되었스비다. 수수료 {0}원이며, 잔액은 {1} 원입니다.".format(commission, balance-money-commission))
#         return commission, balacne-money-commission
#     else:
#         print("출금이 완료되지 않았습니다. 잔액은 {0}원입니다.".format(balance))
#         return balance

# balance = 0      #실행하기 위한 입력값
# balance = deposit(balance, 1000)  
# balance = withdraw(balance, 2000)
# balance = withdraw(balance, 500)
# balance = withdraw_night(balance, 500)


# #가변인자 (7-5)
# def profile(name, age, *language):
#     print("이름 : {0}\t나이 : {1}\t".format(name, age), end=" ")
#     for lang in language:
#         print(lang, end=" ")
#     print()

# profile("유재석", 20, "python", "Java", "C", "C++", "C#", "Javascript")
# profile("김태호", 25, "Kotlin", "Swift")


# #(7-6) 지역변수와 전역변수
# gun=10

# def checkpoint(soldiers): #경계근무
#     global gun #전역 공간에 있는 gun 사용
#     gun = gun-soldiers
#     print("[함수 내] 남은 총: {0}".format(gun))
#     return gun

# print("전체 총: {0}".format(gun))
# gun = checkpoint(2) 
# print("남은 총 : {0}".format(gun))

# #(8-1) 표준입출력, 출력포멧 , (8-3)파일 입출력
# answer=input("아무값이나 입력하세요 : ")
# #answer=10
# print(type(answer))
# print("입력하신 값은 "+ answer +"입니다")

# #얘는 아마 아마 나한테 score.txt파일이 있어야 하는거 같음
# score_file = open ("score.txt", "r", encoding="utf8")
# lines = score_file.readlines() #list형태로 저장
# for line in lines:
#     print(line)
# score_file.close()

# #(8-4)pickle
# import pickle
# profile_file=open("profile.pickle", "rb") #프로파일.피클 파일 있다는 가정하에 쓰여진 코드
# profile = pickle.load(profile_file)
# print(profile)
# profile_file.close()

# #학생들 정보를 한꺼번에 가져오면 아래처럼 함수로 만들수 있
# def student_info(name, age, location):
#     return "Name: {0}, Age: {1}, location: {2}".format(name, age, location)

# student1 = student_info("강유민", 23, "서울")
# student2 = student_info("홍길동", 17, "부산")
# student3 = student_info("김철수", 20, "대구")

# #학생 정보 출력
# print(student1)
# print(student2)
# print(student3)

# #CLASS에서는 각 객체의 속성을 따로 뽑아낼 수 있다. 그래서 아래 함수는 오류
# print(student1.name)
# print(student2.age)
# print(student1.locaton)

# #class (9-1)
# #_init_ (9-2)
# # 멤버변수(9-3)
# class student:
#     def __init__(self, name, age, location):
#         self.name = name  
#         self.age = age
#         self.location = location
#     def __str__(self):
#         return f"Name: {self.name}, Age: {self.age}, Location: {self.location}"

# class Classroom:
#     def __init__(self, *students_info):
#         self.students =[]
#         for info in students_info:
#             self.add_student(*info)

#     def add_student(self, name, age, location):
#         student = Student(name, age, location)
#         self.students.append(student)

#     def list_students(self):
#         for students in self.students:
#             print(student)

# #부모클래스
# class Animal:
#     def __init__(self, name, sound):
#         self.name=name
#         self.sound = sound

#     def make_sound(self):
#         print("{0} makes a {1} sound".format(self.name, self.sound))

# #자식 클래스(Animal 클래스 상속)
# class Dog(Animal):
#     def __init__(self, name, sound, breed):
#         Animal.__init__(self, name, sound)
#         #super().__init__(name, "bark")
#         self.sound = sound
#         self.breed = breed

# #자식 클래스(Animal 클래스 상속)
# class Cat(Animal):
#     def __init__(self, name, sound, color):
#         Animal.__init__(self, name, sound)
#         self.sound = sound
#         self.color = color

#     def info(self):
#         print(f"{self.name} is a {self.color} cat and it meows")

# #객체 생성
# dog = Dog("Buddy", "bark", "Golden Retriever")
# cat = Cat("Whiskers", "meow", "black")

# #메서드 호출
# dog.make_sound() #Buddy makes a bark sound
# dog.info()       #Buddy is a Golden Retriever and it barks.

# cat.make_sound() #Whiskers makes a meow sound.
# cat.info()       #whiskers s a black cat and it meows.



# #try except 문
# try:
#     print("나누기 전용 계산기입니다.")
#     num1 = int(input("첫번째 숫자를 입력하세요 : "))
#     num2 = int(input("두번째 숫자를 입력하세요 : "))
#     print("{0} / {1} = {2}".format(num1, num2, int(num1/num2)))
# except ValueError: 
#     print("에러! 잘못된 값을 입력하였습니다.")
# except ZeroDivisionError as err:
#     print(err)
# except Exception as err:
#     print("알 수 없는 에러가 발생하였습니다.")
#     print(err)


# #모듈
# import theater_module
# theater_module.price_morning(4)
# theater_module.price_soldier(5)

# #패키지
# import travel.thailand
# trip_to = travel.thailand.ThailandPackage()
# trp_to.detail()

# from travel.thailand import ThailandPackage
# trip_to = ThailandPackage()
# trip_to.detail()

# from travel import vietnam
# trip_to = vietnam.vietnamPackage()
# trip_to.detail()


# #glob: 경로내의 폴더/파일 목록 조회(윈도우 dir)
# #import glob
# #print(glob.glob("*.py")) #확장자가 py인 모든 파일

# #os: 운영체제에서 제공하는 기본 기능
# # import os
# #print(os.getcwd())  #현재 디렉토리 표시

# #folder = "sample_dir"

# if os.path.exists(folder):
#     print("이미 존재하는 폴더입니다.")
#     os.rmdir(folder)
#     print(folder, "폴더를 삭제하였습니다.")

# else:
#     os.makedirs(folder) #폴더 생성
#     print(folder, "폴더를 생성하였습니다.")
# print(os.listdir())

# import time
# print(time.localtime)



# """함수 그래프 그리기
# sin(x) 함수를 지정한 범위 [0, 3Pi]"""

# import numpy as np
# import matplotlib.pyplot as plt

# def func(x):
#     return np.sin(x)

# if __name__ == "__main__":
#     x = np.linspace(0, np.pi *3)
#     plt.plot(x, func(x))
#     plt.grid(True)
#     plt.show()

# #코싸인 만들기
# import numpy as np
# import matplotlib.pyplot as plt

# def func(x):
#     return np.cos(x)

# if __name__ == "__main__":
#     x = np.linspace(0, np.pi *3)
#     plt.plot(x, func(x))
#     plt.grid(True)
#     plt.show()

# # 3x+5
# import numpy as np
# import matplotlib.pyplot as plt

# def func(x):
#     return 3*x+5

# if __name__ == "__main__":
#     x = np.linspace(0, np.pi *3)
#     plt.plot(x, func(x))
#     plt.grid(True)
#     plt.show()

# #로그

# import numpy as np
# import matplotlib.pyplot as plt

# def func(x):
#     return np.log(x)

# if __name__ == "__main__":
#     x = np.linspace(0, np.pi *3)
#     plt.plot(x, func(x))
#     plt.grid(True)
#     plt.show()


# #지수함수
# import numpy as np
# import matplotlib.pyplot as plt

# def func(x):
#     return np.exp(x)

# if __name__ == "__main__":
#     x = np.linspace(0, np.pi *3)
#     plt.plot(x, func(x))
#     plt.grid(True)
#     plt.show()


# #파일의 데이터로 그래프 그리기
# #input.csv로 부터 데이터를 읽어들여서 그래프로 출력

import os
os.chdir(os.path.abspath(os.path.dirname(__file__)))
# print(os.path.abspath(os.path.dirname(__file__)))

# #소스코드의 실행 디렉토리와 데이터파일의 디렉토리가 일치하도록 조정
# import matplotlib.pyplot as plt

# x = []
# y = [] 

# with open("input.csv", "r") as f:
#     for line in f.readlines():
#         items = line.split(" ")
#         x.append(float(items[0]))
#         y.append(float(items[1]))

# if __name__ == "__main__":
#     plt.scatter(x,y)
#     plt.xlim(0,1)
#     plt.ylim(-1.5, 1.5)
#     plt.grid(True)
#     # plt.savefig("data_plot_1.png", bbox_inches="tight")
#     plt.show()


# #해석 함수의 곡선 그리기

# import numpy as np
# import matplotlib.pyplot as plt

# x = np.linspace(0, 5)
# f = lambda x: np.cos(x)*np.cosh(x)-1
# plt.plot(x,f(x))
# plt.show()



# #데이터를 다운로드 해서 그래프 그리기
# import numpy as np
# import matplotlib.pyplot as plt

# year, nspots, sd, n1, n2 = np.loadtxt("SN_y_tot_V2.0.csv", \
#                                        delimiter= ';', unpack=True)
# plt.plot(year, nspots)
# plt.show()


# #눈금선 축 및 플롯 제목 넣기
# import numpy as np
# import matplotlib.pyplot as plt

# x = np.linspace(0, 5)
# f = lambda x: np.cos(x)*np.cosh(x)-1
# plt.plot(x, f(x))
# plt.show()
# #추가 버전
# import numpy as np
# import matplotlib.pyplot as plt

# x = np.linspace(0, 5)
# f = lambda x: np.cos(x)*np.cosh(x)-1
# plt.plot(x, f(x))

# plt.grid()
# plt.xlabel('x')
# plt.ylabel('f(x)')
# plt.title('plot of  cos(x)*cosh(x)-1')
# plt.show()
# plt.plot(x, f(x), color = 'r', linestyle = '--', linewidth = '2.5')
# plt.show()




# #10월 1일 수업
# #figure object
# import numpy as np
# import matplotlib.pyplot as plt

# x = np.linspace (0, np.pi, 100)
# fun1 = lambda x: np.sin(x)
# fun2 = lambda x: np.cos(x)

# plt.figure()
# plt.plot(x, fun1(x), c='k', label='sin(x)')
# plt.plot(x, fun2(x), c='k', ls='--', label='cos(x)')
# plt.grid()
# plt.xlabel('x')
# plt.ylabel('sin(x) and cos(x)')
# plt.title('trig functions')
# plt. legend()

# plt.figure()
# plt. plot(fun1(x), fun2(x), c='k')
# plt.grid()
# plt.xlabel('sin(x)')
# plt.ylabel('cos(x)')
# plt.title('cos(x)')
# plt.title('cos(x) vs sin(x) for x=0 to p')

# plt.show()



# #히스토그램
# import os

# os.chdir(os.path.abspath(os.path.dirname(__file__)))

# import numpy as np
# import matplotlib.pyplot as plt

# data = np.loadtxt("hist.csv")
# n, bins, p = plt.hist(data, bins=40, color="k")
# plt.xlim(0,12)
# plt.title("Energy Spectrum")
# plt.xlabel("Energy(keV)")
# plt.ylabel("Intensity #")
# plt.grid()
# plt.show()


# #혼자 해보는 과제 
# import os

# os.chdir(os.path.abspath(os.path.dirname(__file__)))

# import numpy as np
# import matplotlib.pyplot as plt

# data = np.loadtxt("bar.csv", encoding="utf-8-sig")
# country = ["중국", "미국", "독일", "인도", "스페인", "영국", "프랑스", "브라질", "캐나다", "이태리"]
# plt.bar(country, data, color="k")
# plt.xlim(0,12)
# plt.title("21년 국가별 풍력발전 용량")
# plt.xlabel("국가")
# plt.ylabel("발전 용량")
# plt.grid()
# plt.show()


# #polar plot
# import numpy as np
# import matplotlib.pyplot as plt

# theta = np.linspace(0., np.pi*1, 100)

# f=lambda th: np.sin(th)*np.cos(th)
# plt.polar(theta, f(theta), c='k')
# plt.title('Polar plot of sin(x)*cos(x)')
# plt.show()




# #2차원 히스토그램
# #libraries
# import matplotlib.pyplot as plt
# import numpy as np
# import pandas as pd

# #create data
# size = 100000
# df = pd.DataFrame({
#     'x': np.random.normal(size=size),
#     'y': np.random.normal(size=size)
# })
# df.head()

# #df에서 x와 y를 가져옵니다
# x = df['x']
# y = df['y']


# #2D 히스토그램을 axs[0,0]에 그리기
# plt.hist2d(x, y, bins=(100, 100), cmap=plt.cm.jet)
# plt.title('2D Histogram')

# plt.show()



# #polar plot
# import numpy as np
# import matplotlib.pyplot as plt

# theta = np.linespace(0., np.pi*1, 100)

# f= lambda th: np.sin(th)*np.cos(th)
# plt.polar(theta, f(theta), c='k')
# plt.title('Polar Plot of sin(x)*cos(x)')
# plt.show()



# import os
# os.chdir(os.path.abspath(os.path.dirname(__file__)))

# import numpy as np
# import matplotlib.pyplot as plt
# x=[]
# y=[]

# with open("input.csv", "r") as f:
#     for line in f.readlines():
#         _x, _y = [float(i) for i in line.split(" ")]
#         x.append(_x)
#         y.append(_y)
# coefficients = np.polyfit(x,y, 2) #2는 다항식의 차수를 의미함
# poly_eq = np.poly1d(coefficients) #다항식 생성

# #피팅된 함수에 따라 y값을 계산
# y_fit = poly_eq(x)

# #원래 데이터와 피팅된 함수를 그래프로 표현
# plt.scatter(x,y,label='original Data', color='blue') #원본 데이터 산점도
# plt.plot(x,y_fit, label='Fitted Polynomial', color='red') # 피팅된 다항식

# #그래프 꾸미기
# plt.xlabel('x')
# plt.ylabel('y')
# plt.legend()
# plt.title(f'Polynomial Fit (Degree: 2)\nEquation: {coefficients[0]:.2f}x^2 +{coefficients[1]:.2f}x + {coefficients[2]:.2f}')
# plt.grid(True)

# #그래프 출력
# plt.show()




# degs = [1,2,3,4,5,8,14,18]
# new_x = np.linspace(0,1)
# plt.figure(figsize=(8,10))
# for idx, deg in enumerate(degs):
#     coef = np.polyfit(x, y, deg)
#     #계수 연산
#     fit = np.poly1d(coef)
#     #R^2값 계산
#     sst = np.sum(np.power(y - np.average(y), 2))
#     ssr = np.sum(np.power(y - fit(x), 2))
#     sqr = 1-(ssr/sst)
#     print(f"======= DEG: {deg}, R^2:{sqr:.3f} =======")
#     print(coef)

#     #서브플롯 명령
#     ax = plt.subplot(4, 2, idx + 1)
#     ax.set_xlim(0,1)
#     ax.set_ylim(-1, 1)
#     ax.text(0.05, -0.9, f"DEG: {deg}, $R^2$:{sqr:.3f}", fontsize=10)
#     ax.plot(x, y, ",k")
#     ax.plot(new_x, fit(new_x), "--r", label="DEG: {}".format(deg))
# plt.savefig("01_data_fitting.png", bbox_inches="tight")
# plt.show()




# #도함수 구하기
# import matplotlib.pyplot as plt
# import numpy as np

# def f(x):
#     return 3*x**2+2*x+6

# def g(func, x):
#     y=[]
#     h=0.01
#     for _x in x:
#         y.append((func(_x+h)-func(_x))/h)
#     return np.array(y)

# if __name__=="__main__":
#     x=np.linspace(0,10)
#     ax1=plt.subplot(2,1,1)
#     ax1.set_title("original function")
#     ax1.set_xlim(0,10)
#     ax1.set_ylim(0,400)
#     ax1.axes.xaxis.set_ticklabels([])
#     ax1.plot(x,f(x))
#     ax1.grid(True)
#     ax2 = plt.subplot(2, 1, 2)
#     ax2.set_title("Differential functon")
#     ax2.set_xlim(0,10)
#     ax2.set_ylim(0,200)
#     ax2.plot(x, g(f,x))
#     ax2.grid(True)
#     plt.show()


# #사인함수랑 사인함수 도함수 그래프 같이 나타내기
# import matplotlib.pyplot as plt
# import numpy as np

# def f(x):
#     return np.sin(x)

# def g(func, x):
#     y = []
#     h = 0.01
#     for _x in x:
#         y.append((func(_x + h) - func(_x)) / h)
#     return np.array(y)


# x = np.linspace(0, 10 * np.pi, 1000)

# plt.plot(x, f(x), 'k--', label='sin(x)')
# plt.plot(x, g(f, x), 'r-', label='Derivative of sin(x)')

# plt.grid(True)
# plt.legend()
# plt.xlabel('x')
# plt.ylabel('y')

# plt.show()



# #데이터 불러와서 미분하기
# import os
# os.chdir(os.path.abspath(os.path.dirname(__file__)))

# import numpy as np
# import matplotlib.pyplot as plt

# x=[]
# y=[]

# with open("input.csv", "r") as f:
#     for line in f.readlines():
#         _x, _y = [float(i) for i in line.split(" ")]
#         x.append(_x)
#         y.append(_y)

#         def g(x,y):
#             new_x =[]
#             new_y =[]
#             for idx in range(len(x) -1):
#                 new_x.append((x[idx] +x[idx+1])/2)
#                 new_y.append((y[idx+1] - y[idx])/(x[idx+1] - x[idx]))
#             return new_x, new_y
#         if __name__=="__main__":
#             fit = np.poly1d(np.polyfit(x,y,2))
#             fit_x = np.linspace(0,1)
#             fit_y = fit(fit_x)

#     #그래프1: 원시 데이터
#     ax1 = plt.subplot(2,1,1)
#     ax1.set_title("orignal function")
#     ax1.set_xlim(0,1)
#     ax1.set_ylim(-2, 2)
#     ax1.axes.xaxis.set_ticklabels([])
#     ax1.scatter(x,y)
#     ax1.grid(True)

#     #그래프2:미분한 데이터
#     ax2 = plt.subplot(2,1,2)
#     ax2.set_title("Diffenrential function")
#     ax2.set_xlim(0,1)
#     ax2.set_ylim(-20,20)
#     ax2.plot(fit_x[:-1], np.diff(fit_y)/(fit_x[1] - fit_x[0]), "k--")

#     new_x, new_y =g(x,y)
#     ax2.scatter(new_x, new_y)

#     ax2.grid(True)

#     plt.show()



# #적분하기
# import numpy as np
# import matplotlib.pyplot as plt
# from scipy.integrate import trapezoid

# h=0.01
# min_x=1
# max_x=5

# def f(x):
#     return 3*x**2+2*x+6

# def int_f(func, x_min, x_max, h):
#     output = 0
#     x= np.arange(x_min, x_max, h)
#     for idx in range(len(x)-1):
#         output+= (func(x[idx])+func(x[idx+1]))*h/2
#     return output

# if __name__=="__main__":
#     x = np.linspace(0,8)
#     x_inf = np.arange(min_x, max_x, h)
#     y_inf =f(x_inf)
#     x_inf = np.concatenate(([x_inf[0]], x_inf, [x_inf[-1]]))
#     y_inf = np.concatenate(([0], y_inf,[0]))

#     plt.plot(x, f(x))
#     plt.fill(x_inf, y_inf, "r", alpha=0.5)
#     plt.text(0.1, 55, f"TZ int: {int_f(f, min_x, max_x, h):.3f}")
#     plt.text(0.1, 65, f"SCIPY: {trapezoid(f(x_inf), x_inf, h):.3f}")
#     plt.grid(True)
#     plt.xlim(0,8)
#     plt.ylim(0,200)
#     plt.show()



# import numpy as np
# #1차원 배열 결합
# arr1 = np.array([1,2,3])
# arr2 = np.array([4,5,6])
# result = np.concatenate((arr1, arr2))
# print(result) #출력:[1.2.3.4.5.6]



# #사다리꼴 합을 이용한 연속함수 적분
# #1. 사다리꼴 합을 통한 적분식 모듈 만들기
# def trap1(f, a, b, n=100):
#     x=a 
#     h=(b-a)/n
#     sm=0
#     integral_values=[0]

#     for i in range(n-1):
#         ar = (f(x) + f(x+h))/2*h
#         sm += ar #면적 누적의 합
#         integral_values.append(sm) #누적된 적분 값을 리스트에 추가
#         x += h 

#     return np.linspace(a,b,n), integral_values #적분 값을 반환

# #2.사다리꼴 합을 통한 적분식 모듈 만들기
# import matplotlib.pyplot as plt
# import numpy as np

# from Trap1_function import trap1
# def f(t): 
#     return t*np.cos(t)

# #적분 결과를 y에 저장합니다.
# t,y =trap1(f, 0., np.pi/2)

# #t에 대한 f(t)와 적분 값을 함께 플로팅합니다.
# plt.plot(t,y,label='integral of f(t)')
# plt.plot(t, f(t), label='f(t)', linestyle='--')
# plt.xlabel('t')
# plt.ylabel('Value')
# plt.title('Plot of f(t) and its integral over time')
# plt.legend()
# plt.grid()
# plt.show()


# #가우시안 계산 결과 보기
# #1.Numpy의 trap함수를 사용
# import numpy as np

# from Trap1 functon import trap2

# stdnormdens = lambda z: 1 / np.sqrt(2*np.pi)*np.exp(-1/2*z**2)
# a=-1.3
# b=-0.3
# p=trap2(stdnormdens, a, b)
# print('probabilityl={0:6.1f}%'.format(P*100))
# return np.linspace(a,b,n), integral_values #적분값을 반환

# def trap2(f, a, b, n=100):
#     x=a #x를 구간 왼쪽 a로 설정
#     h=(b-a)/n #간격계산
#     sm=0 #적분 합을 0으로 설정
#     for i in range (n-1): #면적을 누적하여 합하기 위한 for loop
#         ar = (f(x) + f(x+h))/2*h #현재 간격에서의 면적
#         sm=sm+ar #면적의 누적의 합
#         x=x+h #다음 간격으로 x를 진행
#     return sm #전체 면적 반환


# #2.SCIPY의 starts 함수를 사용
# import scipy.starts
# print(scipy.starts.norm(0,1).cdf(0.32))
# print(scipy.starts.norm(0,1).ppf(0.6255158347233201))

# from scipy import starts

# mu=100
# sigma=10
# a=75
# b=95

# f=starts.norm.pdf(b, mu, sigma)
# print('normal density = {0:6.4f}'.format(f))

# cp1=starts.norm.cdf(b, mu, sigma)
# cp2=starts.norm.cdf(a, loc=mu, scale=sigma)
# p=cp1-cp2
# print('probability={0:5.1f}%'.format(p*100))




# #과제
# import numpy as np
# import matplotlib.pyplot as plt
# from scipy.optimize import curve_fit

# # 1. 데이터 불러오기
# data = np.loadtxt("hist2.csv", delimiter=",")

# x = data[:, 0]
# y = data[:, 1]


# # 2. 가우시안 함수 정의
# def gaussian(x, A, mu, sigma):
#     return A * np.exp(-(x - mu)**2 / (2 * sigma**2))


# # 3. 가우시안 함수 두 개의 합 정의
# def double_gaussian(x, A1, mu1, sigma1, A2, mu2, sigma2):
#     return (gaussian(x, A1, mu1, sigma1)
#             + gaussian(x, A2, mu2, sigma2))


# # 4. 피팅 수행
# initial_guess = [1100, 1.0, 0.25, 550, 2.0, 0.5]

# popt, pcov = curve_fit(
#     double_gaussian,
#     x,
#     y,
#     p0=initial_guess,
#     bounds=(
#         [0, 0.5, 0.01, 0, 1.3, 0.01],
#         [2000, 1.4, 1.0, 1500, 2.8, 1.5]
#     ),
#     maxfev=20000
# )

# A1, mu1, sigma1, A2, mu2, sigma2 = popt


# # 5. 각 입자의 가우시안 함수 계산
# fit_A = gaussian(x, A1, mu1, sigma1)
# fit_B = gaussian(x, A2, mu2, sigma2)
# fit_total = fit_A + fit_B


# # 6. 각 가우시안 함수의 적분값 계산
# integral_A = A1 * sigma1 * np.sqrt(2 * np.pi)
# integral_B = A2 * sigma2 * np.sqrt(2 * np.pi)

# total_integral = integral_A + integral_B

# ratio_A = integral_A / total_integral * 100
# ratio_B = integral_B / total_integral * 100


# # 7. 피팅 결과 출력
# print("입자 A")
# print(f"A = {A1:.2f}, mu = {mu1:.4f}, sigma = {sigma1:.4f}")
# print(f"적분값 = {integral_A:.2f}")
# print(f"생성 비율 = {ratio_A:.2f}%")

# print("\n입자 B")
# print(f"A = {A2:.2f}, mu = {mu2:.4f}, sigma = {sigma2:.4f}")
# print(f"적분값 = {integral_B:.2f}")
# print(f"생성 비율 = {ratio_B:.2f}%")


# # 8. 그래프 그리기
# plt.figure(figsize=(10, 6))

# plt.scatter(x, y, color="black", s=20, label="Measured data")
# plt.plot(x, fit_total, color="red", label="Total fit")
# plt.plot(x, fit_A, "--", label="Particle A")
# plt.plot(x, fit_B, "--", label="Particle B")

# plt.xlabel("Energy")
# plt.ylabel("Count")
# plt.title("Double Gaussian Fit")
# plt.legend()
# plt.grid()
# plt.show()



# #오일러-뉴턴 방식을 통한 방정식 풀이
# #1.EX1 종단 속도 구하기
# import numpy as np
# import matplotlib.pyplot as plt

# G=9.81
# m=1
# c=0.1

# def tarminal_velocity(t,v):
#     dvdt = (m*G-c*(v**2))/m
#     return dvdt

# def euler(f, x0, xmax, y0, h):
#     x=x0
#     y=y0
#     xsol=np.arrary([x])
#     ysol=np.arrary([y])
#     n=int((xmax-x0)/h)
#     for i in range(n):
#         y=y+h*f(x,y)
#         x=x=h
#         xsol=np.append(xsol, x)
#         ysol=np.append(ysol,y)

#     return xsol, ysol

# h= [0.5,0.1,0.01]
# x1, y1= euler(terminal_velocity, 0, 5, 0, h[0])
# x2, y2 = euler(terminal_velocity, 0, 5, 0, h[1])
# x3, y3 = euler(terminal_velocity, 0, 5, 0, h[2])
# plt.plot(x1, y1, color = 'red', linestyle = 'dotted', label=r'h=0.5')
# plt.plot(x2, y2, color = 'green', linestyle= '--', label=r'h=0.1')
# plt.plot(x3, y3, color = 'blue', linestyle = '-', label=r'h=0.01')
# plt.xlabel(r'$t$')
# plt.ylabel(r'velocity')
# plt.ylim([-0.5,12])
# plt.title("Terminal Velocity")
# plt.legend()
# plt.show()

# #EX2 미분방정식
# def euler(f, y0, t0, tf, h):
#     t=[]
#     t.append(t0)
#     y=[]
#     y.append(y0)
#     i=0
#     while True:
#         i=i+1
#         t.append(t[i-1]+h)
#         if t[i]>tf:
#             t[i] = tf
#             h=t[i] - t[i-1]
#         y.append(y[i-1]+f(t[i-1], y[i-1])*h)
#         if t[i] >=tf: break
#     return t, y

# import numpy as np
# import matplotlib.pyplot as plt
# from Euler_function import euler
# def f(t, y):
#     dy=-0.05*y+2
#     return dy

# t0=0
# tf=80
# y0=0
# h=10
# t,y = euler (f, y0, t0, tf, h)

# def fa(t):
#     return 40*(1-np.exp(-0.05*t))

# ta=np.linspace(t0, tf)

# plt.scatter(t, y, c='k', marker='o', label = 'Euler Method')
# plt.plot (ta, fa(ta), c='k', ls='--', label = 'True Solution')
# plt.grid()
# plt.title('Comparsion of True solution and quadrature by Euler method')
# plt.xlabel('$t$')
# plt.ylabel('$y$')
# plt.legend()
# plt.show()



# #호인 함수의 파이썬 코드
# import numpy as np

# def heun(f, y0, t0, tf, h, ea=1.e-7):
#     n = int ((tf-t0)/h) #간격의 수 계산
#     t= np.zeros(n) #t와 y에 빈열 생성
#     y=np.zeros(n)
#     y[0]=y0
#     t[0]=t0

#     for i in range(n): #열 채우기
#         t[i]=i*h
#     if t[n-1]<tf: #고려해야할 간격이 남았는지 확인
#         t=np.append(t,tf)
#         y=np.append(y,0)
#     for i in range(n):
#         h = t[i+1]-t[i] #이번 간격에서의 h
#         y1=y[i] +f(t[i], y[i]*h) #예측기 단계
#         while True: #반복 loop
#             fbar=(f(t[i], y[i])+ f(t[i+1], y1))/2 #평균
#             y2= y[i]+fbar*h #수정기 단계
#             if abs((y1-y2)/y2) < ea: break #수렴확인
#             y1=y2 #아직 수렴 안되었으면, 반복
#         y[i+1]=y2 #수렴되었으면 y값 설정
#     return t,y


# #연립 미분방정식 풀기
# import numpy as np
# import matplotlib.pyplot as plt
# from Heun_function import heun

# def f(t,y):
#     dy=-0.05*y+2
#     return dy

# t0=0
# tf=80
# y0=0
# h=10
# t,y=heun(f, y0, t0, tf, h)

# def fa(t):
#     return 40*(1-np.exp(-0.05*t))

# ta = np.linspace (t0, tf)

# plt.scatter(t, y, c='b', marker='o', label='Heun Method')
# plt.plot (ta, fa(ta), c='k', ls='--', label='True Soluton')
# plt.grid()
# plt.title('Comparison of Tru solution and quadrature by Heun method')
# plt.xlabel('$t$')
# plt.ylabel('$y$')
# plt.legend()
# plt.show()

# #연립미분방정식 풀기 2
# import numpy as np
# def eulerm(f, y0, t0, tf, h):
#     n=len(y0) #방정식의 수
#     m=int((tf-t0)/h)+1 #간격의 수
#     t=np.zeros(m) #빈 열
#     y=np.zeros((m,n)) #빈 2차원 열
#     y[0, :]=y0 #y에 할당된 초기조건 (y0) y[0.:]는 배열 y의 0번째 행
#     for i in range (1,m): #현재 간격 끝에서 t
#         t[i]=t0 + i*h #현재 간격 끝에서 t
#         if t[i]>tf: #tf를 초과하는지 확인
#             t[i]=tf #초과하면, t[i]를 tf로 설정
#             h=t[i]-t[i-1] #이후 h를 조정
#         y[i]=y[i-1,:]+f(t[i-1], y[i-1,:])*h #오일러 
#     return t, y



# import numpy as np
# import matplotlib.pyplot as plt
# from Euler_m_function import eulerm

# def f(t,y):
#     dy=np,zeros(2)
#     dy[0]=-2*y[0]**2 + 2*y[0]+y[1]-1
#     dy[1] = -y[0] -3*y[1]**2 +2*y[1] +2
#     return dy

# t0=0
# tf=2
# y0=np.array([2., 0.])
# h=0.01
# t,y=eulerm(f, y0, t0, tf, h)

# plt.plot(t, y[:, 0], c='k', label='x1')
# plt.plot(t, y[:,1], c='k', ls='--', label='x2')
# plt.grid()
# plt.title('Modifed Euler mothod to solve multi diff eqs')
# plt.xlabel('$t$')
# plt.ylabel('x1 and x2')
# plt.legend()
# plt.show()


# import numpy as np
# import matplotlib.pyplot as plt
# from Euler_m_function import eulerm

# g=9.801 #m/s^2
# m=10 #kg
# b=5 #N/[ms]
# k1=1 #N/m
# k2=1
# xleq=0
# x2eq=0
# v0=0 #m/s
# x0=1 #m

# def f(t,y):
#     v=y[0]
#     x=y[1]
#     dy=np.zeros(2)
#     dy[0]=1/m*(-b*v-k1*(x-x1eq))-k2*(x-x2eq)
#     dy[1]=v
#     return dy

# t0=0
# tf=20 #초
# y0=np.array([v0, x0])
# h=0.01 #초
# t,y=eulerm(f, y0, t0, tf, h)

# plt.plot(t, y[:,1], c='k', label='displacement[m]')
# plt.plot(t, y[:,0], c='k', ls='--', label='velocity[m/s]')
# plt.grid()
# plt.title('Eulerm to solve the 2nd order diff eqs')
# plt.xlabel('time[s]')
# plt.ylabel('displacement & velocity')
# plt.legend()
# plt.show()




# import numpy as np
# import matplotlib.pyplot as plt
# from Euler_m_function import eulerm

# g=9.801 #m/s^2
# m=501000 #kg
# cd=4.3e-40 #kg/m
# def f(t,yy):
#     vx=yy[2]
#     vy=yy[3]
#     dy=np.zeros(4)
#     dy[0]=vx
#     dy[1]=vy
#     dy[2]=-cd*vx*np.sqrt(vx**2+vy**2)/2/m
#     dy[3]=-g-cd*vy*np.sprt(vx**2+vy**2)/2/m
#     return dy

# t0=0
# tf=2.7
# v0=67
# theta=9*np.pi/180
# y0=10
# yy0=np.array([0,y0,v0*np.cos(theta),v0*np.sin(theta)])
# h=0.01
# t,y=eulerm(f, yy0, t0, tf, h)
# xp=y[:,0]

# yp=np.tan(theta)*xp-g/2/v0**2/np.cos(theta)**2*xp**2+y0

# plt.plot(t, y[:,0], y[:,1], c='k', label='drag')
# plt.plot(xp, yp, c='k', ls='--', label='no drag')
# plt.grid()
# plt.title('2D trajectory')
# plt.xlabel('range-m')
# plt.ylabel('elevation-m')
# plt.legend()
# plt.show()


# import numpy as np
# import matplotlib.pyplot as plt

# a=3
# b=2
# c=1
# d=2

# def lveq(t,y):
#     dydt0=a*y[0]-b*y[0]*y[1]
#     dydt1=c*y[1]-d*y[0]*y[1]
#     return np.array([dydt0,dydt1])

# def RK4(f,h,t0,tmax,y0):
#     n=nt((tmax-t0)/h)
#     t=t0
#     y=y0
#     m=len(y0)
#     tsol=np.zeros(n+1)
#     ysol-np.zeros([n+1, m])
#     tsol[0]=t
#     ysol[0,:]=y
#     for i in range(n):
#         k1=f(t,y)
#         k2=f(t+0.5*h, y+0.5*h*k1)
#         k3=f(t+0.5*h, y+0.5*h*k2)
#         k4=f(t+h, y+h*k3)
#         y=y+h*(k1 + 2*k2 + 2*k3 + k4)/6
#         t=t+h
#         tsol[i+1]=t
#         ysol[i+1, :]=y
#     return tsol, ysol

# h=0.01
# t0, tmax=0,20
# y0=np.array([1.9,1.7])
# t,y=RK4(lveq, h, t0, tmax, y0)
# plt.plot(t, y[:,0], label=r'$x$''(prey)')
# plt.plot(t, y[:,1], label=r'$y$''(predator)')
# plt.xlabel(r'$t$')
# plt.ylabel(r'$x, y$''(population)')
# plt.legend()
# plt.title("Lotka-Volterra Equation")
# plt.show()


# # iris

# from sklearn import datasets
# #붓꽃 데이터셋 로드
# iris = datasets.load_iris()

# #데이터 전체 출력
# print("Iris Dataset Overview\n")
# print("Keys:", iris.keys(), "\n")

# print("Description:\n", iris['DESCR'][:2000], "\n...")
# print("\nFeature Names:\n", iris['feature_names'], "\n")

# print("Data (features):\n", iris['data'], "\n")
# print("Target (class labels):\n", iris['target'])

# #iris dataset을 내 컴퓨터에 csv 파일로 저장하기
# import os 
# os.chdir(os.path.abspath(os.path.dirname(__file__)))

# import pandas as pd
# from sklearn.datasets import load_iris

# iris = load_iris()

# iris_df = pd.DataFrame(data=iris['data'], columns=iris['feature_names'])
# iris_df['target'] = iris['target']

# iris_df.to_csv("iris_dataset.csv", index=False) #현재 작업 디렉토리에 저장

# #저장한 iris dataset을 통해 sepal width vs sepal length 분포도 그리기
# from sklearn import datasets

# iris=datasets.load_iris()

# import matplotlib.pyplot as plt

# fig, ax = plt.subplots()
# scatter = ax.scatter(iris.data[:, 0], iris.data[:, 1], c=iris.target)
# ax.set(xlabel=iris.feature_names[0], ylabel= iris.feature_names[1])
# ax.legend(
#     scatter.legend_elements()[0],
#     iris.target_names,
#     loc="lower right", 
#     title="Classes"
# )

# plt.show()




# #Scikit Learn의 knn알고리즘을 이용해서 학습 테스트
# import os
# os.chdir(os.path.abspath(os.path.dirname(__file__)))

# import pandas as pd

# from sklearn.datasets import load_iris
# iris_dataset = load_iris()

# iris = pd.read_csv("iris.csv")
# iris.head()


# x_iris = iris[["sepal.length", "sepal.width", "petal.length", "petal.width"]]
# y_iris = iris[["variety"]]

# #컬럼값 변경
# x_iris_columns = ['sepal length (cm)', 'sepal width (cm)', 'petal length (cm)', 'petal width (cm)']
# x_iris.columns = x_iris_columns
# x_iris.head(5)
# y_iris
# y_iris['variety'].unique()

# #print("x_axis", x_iris_columns)
# #print("y_axis", y_iris)

# #함수를 이요해서 나누기
# from sklearn.model_selection import train_test_split
# x_train, x_test, y_train, y_test = train_test_split(x_iris, y_iris, test_size=0.3, random_state=0)

# print("x_train 크기: {}".format(x_train.shape))
# print("y_train 크기: {}".format(y_train.shape))

# print("x_test 크기: {}".format(x_train.shape))
# print("y_test 크기: {}".format(y_train.shape))


# from sklearn.neighbors import KNeighborsClassifier
# knn = KNeighborsClassifier(n_neighbors=3)

# x_train
# y_train
# print(y_train.shape)
# print(y_train.values.ravel().shape)

# knn.fit(x_train, y_train.values.ravel())

# import numpy as np

# Our_x = np.array([[5, 2.9, 1, 0.2]])
# Our_x
# #임의의 데이터로 prediction
# prediction = knn.predict(Our_x)
# y_pred = knn.predict(x_test)
# print("예측: {}".format(prediction))

# y_test_flatten = np.array(y_test).flatten()



# print("테스트 세트의 정확도: {:.2f}".format(np.mean(y_pred == y_test_flatten)))
# print("테스트 세트의 정확도: {:.2f}".format(knn.score(x_test, y_test_flatten)))




# #11/5 수업
# #linear regression 1: linear fit from given data
# import matplotlib.pyplot as plt

# x=[5,7,8,7,2,17,2,9,4,11,12,9,6]
# y=[99,86,87,88,100,86,103,87,94,78,77,85,86]

# plt.scatter(x,y)
# plt.show()


# import matplotlib.pyplot as plt
# from scipy import stats

# x=[5,7,8,7,2,17,2,9,4,11,12,9,6]
# y=[99,86,87,88,100,86,103,87,94,78,77,85,86]

# slope, intercept, r_value, p_value, std_err = stats.linregress(x,y)

# def myfunc(x):
#     return slope * x + intercept

# mymodel = list(map(myfunc, x))

# plt.scatter(x,y)
# plt.plot(x, mymodel)
# plt.show()


# import matplotlib.pyplot as plt
# from scipy import stats

# #sample data'
# x=[5,7,8,7,2,17,2,9,4,11,12,9,6]
# y=[99,86,87,88,100,86,103,87,94,78,77,85,86]

# #perform linear regression
# slope, intercept, r_value, p_value, std_err = stats.linregress(x,y)

# #Defne the regression function
# def myfunc(x):
#     return slope * x + intercept

# #generate the model values
# mymodel = list(map(myfunc, x))

# #Scatter plot of the original data
# plt.scatter(x,y, color='blue', label='Data Points')

# #Plot the regression line
# plt.plot(x, mymodel, color='red', label="Regression Line (r={r:.2f}, std_err={std_err:.2f}) ")

# #Add legend
# plt.legend()

# #Display the plot
# plt.xlabel('X')
# plt.ylabel('Y')
# plt.title('Linear Regression Plot')
# plt.show()


# #Predict Future Values
# from scipy import stats

# x=[5,7,8,7,2,17,2,9,4,11,12,9,6]
# y=[99,86,87,88,100,86,103,87,94,78,77,85,86]

# slope, intercept, r, p, std_err = stats.linregress(x,y)

# def myfunc(x):
#     return slope * x + intercept

# prediction = myfunc(10)
# print(prediction)  # Output: 81.87777777777

# #Polynomial Regression
# #START by drawing a scatter plot
# import matplotlib.pyplot as plt

# x=[1,2,3,5,6,7,8,9,10,12,13,14,15,16,18,19,21,22]
# y=[100, 90, 80, 60, 60, 55, 60, 65, 70, 70, 75, 76, 78, 79, 90, 99, 99, 100]

# plt.scatter(x,y)
# plt.show()


# #From numpy polyfit & scikitlearn metrics
# import numpy
# import matplotlib.pyplot as plt
# from sklearn.metrics import r2_score

# #sample data
# x=[1,2,3,5,6,7,8,9,10,12,13,14,15,16,18,19,21,22]
# y=[100, 90, 80, 60, 60, 55, 60, 65, 70, 70, 75, 76, 78, 79, 90, 99, 99, 100]

# #Fit a polynomial regression model of degree 3
# mymodel = numpy.poly1d(numpy.polyfit(x,y,3))

# #Generate line points for the polynomial curve
# myline = numpy.linspace(1,22,100)

# #calculate R-squared value
# r2 = r2_score(y, mymodel(x))

# #plot scatter points and regression line
# plt.scatter(x,y, color='blue', label='Data Points')
# plt.plot(myline, mymodel(myline), color='red', label=f"Polynomial Regression (degree=3, R^2={r2:.2f})")

# #Add labels, title and legend
# plt.xlabel('X')
# plt.ylabel('Y')
# plt.title('Polynomial Regression with R^2 Score')
# plt.legend()
# plt.show()


# #linear regression 2: 
# #Polynomial Regression using sin function with random noise
# import numpy as np
# import matplotlib.pyplot as plt

# print(np.pi)

# #true data
# N=100

# #reshape = 기존 데이터는 유지하고 차원과 형상을 바꿈
# # ex) 3개의 행과 4개의 열로 구성된 배열로 재설정하고 싶으면 reshape(3,4)로 설정
# X = np.linspace(0, 2*np.pi, N).reshape(N,1)
# print(X[:5])  # Display first 5 values of x

# #plot 그리기
# y = np.sin(X)
# plt.plot(X, y)
# plt.scatter(X, y)
# plt.show()



# #Linear Regression 2: Polynomial Regression using sin function with random noise
# import numpy as np
# from matplotlib import pyplot as plt

# print(np.pi)

# #true data
# N=100

# #reshape=기존 데이터는 유지하고 차원과 형상을 바꿈
# X=np.linspace(0,2*np.pi,N).reshape(N, 1)
# print(X[:5])

# #plot   그리기
# y=np.sin(X)
# plt.plot(X,y)
# plt.scatter(X,y)
# plt.show()

# #랜덤 노이즈 만들어주기
# np.random.seed(1)
# y+= 0.3*np.random.randn(N, 1)

# plt.scatter(X,y)
# plt.title('sine wave noise data')
# plt.show()

# #기존 그래프와 함께 plotting
# y=np.sin(X)
# plt.plot(X,y)

# #add noise\
# np.random.seed(1)
# y+= 0.3*np.random.randn(N, 1)

# plt.scatter(X,y)
# plt.title('sine wave data')
# plt.show()

# #shuffle data
# np.random.seed(10)

# #N은 100이므로 0~90까지의 수를 섞어준다
# idx = np.random.permutation(N)
# print(idx)


# shuffle_x = X[idx]
# shuffle_y = y[idx]

# print(shuffle_x[:3])
# print(shuffle_y[:3])

# #3:1의 비율로 train test를 나눔
# n= int(N*(3/4))

# #train data
# x_train = shuffle_x[:n]
# y_train = shuffle_y[:n]

# #test data
# x_test = shuffle_x[n:]
# y_test = shuffle_y[n:]

# #plot
# plt.scatter(x_train,y_train, label= 'train')
# plt.legend()
# plt.title('sine wave train data')
# plt.show()

# plt.scatter(x_test,y_test, label='test' )
# plt.legend()
# plt.title('sine wave test data')
# plt.show()

# from sklearn.linear_model import LinearRegression

# reg = LinearRegression()
# reg.fit(x_train, y_train)

# print('w0: ', reg.intercept_)
# print('w1: ', reg.coef_)

# Pred = reg.predict(x_train)

# plt.figure()
# plt.scatter(x_train, Pred, label= 'pred')
# plt.scatter(x_train, y_train, label= 'target')
# plt.legend()
# plt.title('train data')
# plt.show()

# plt.figure()
# plt.scatter(x_test, reg.predict(x_test), label= 'pred')
# plt.scatter(x_test, y_test, label= 'target')
# plt.legend()
# plt.title('test data')
# plt.show()


# #Linear regression3: polynomial Regression training and test
# import numpy as np
# from matplotlib import pyplot as plt
# from sklearn.linear_model import LinearRegression
# from sklearn.preprocessing import PolynomialFeatures

# N=100

# x=np.linspace (0,2*np.pi, N).reshape(N, 1)

# y=np.sin(x)
# y += 0.3*np.random.rand(N,1)

# poly = PolynomialFeatures(degree=3, include_bias=False)
# sin_new_feature = poly.fit_transform(x)

# print("기존의 x[0]:", x[1])
# print("Feature가 추가된 x[0]:", sin_new_feature[1])

# print(sin_new_feature)


# #shuffle data
# idx=np.random.permutation(N)

# shuffle_x=sin_new_feature[idx]
# shuffle_y=y[idx]

# print(shuffle_x[:3])
# print(shuffle_y[:3])

# n=int(N*(3/4))

# #train data
# x_train = shuffle_x[:n]
# y_train = shuffle_y[:n]

# #test data
# x_test = shuffle_x[n:]
# y_test = shuffle_y[n:]

# reg = LinearRegression()
# reg.fit(x_train, y_train)

# print('w0: ', reg.intercept_)
# print('w1: ', reg.coef_)

# Pred = reg.predict(x_train)

# plt.figure()
# plt.scatter(x_train[:,0], Pred, label= 'pred')
# plt.scatter(x_train[:,0], y_train, label= 'target')
# plt.legend()
# plt.title('train data')
# plt.show()

# test_Pred = reg.predict(x_test)

# plt.figure()
# plt.scatter(x_test[:,0], test_Pred, label= 'pred')
# plt.scatter(x_test[:,0], y_test, label= 'target')
# plt.legend()
# plt.title('test data')
# plt.show()

# x_all = shuffle_x[:]
# y_all = shuffle_y[:]

# all_Pred = reg.predict(x_all)

# plt.figure()
# plt.scatter(x_all[:,0], all_Pred, label= 'pred')
# plt.scatter(x_all[:,0], y_all, label= 'target')
# plt.legend()
# plt.title('all data')
# plt.show()


# #1,2,3 차원 regression
# #11/12
# #Graph 상에 임의로 Dot을 찍어서 차수에 따른 그래프의 변화를 확인한다.
# #데이터와 1차 (선형)회귀

# #1차원 Regression
# from sklearn.linear_model import LinearRegression
# import numpy as np
# import matplotlib.pyplot as plt

# x=np.arange(1,11).reshape(10,1)
# y=np.array([7,8,7,13,16,15,19,23,18,21]).reshape(10,1)

# plt.plot(x,y, 'ro') #ro=red+circle

# axes = plt.gca()
# axes.set_ylim([0, 30])

# plt.show()

# reg=LinearRegression()
# reg.fit(x, y)

# w0 = reg.intercept_
# w1 = reg.coef_

# print('w0: ', w0)
# print('w1: ', w1)

# y_pred=reg.predict(x)

# plt.plot(x, y, 'ro')
# plt.plot(x, y_pred)

# #gca = 그래프의 '축'을 설정
# axes =plt.gca()
# axes.set_xlim([0,11])
# axes.set_ylim([0,30])
# plt.show()



# #2차원 그래프, 2차 다항 회귀
# #np_c=> 1차원 배열 두개를 col방향으로 나열해서 concatenation
# x_2 = np.c_[x, x**2] #다항 회귀
# x_2

# reg = LinearRegression()
# reg.fit(x_2, y)

# w0 = reg.intercept_
# w = reg.coef_

# print('w0: ', w0)
# print('w1: ', w[0][0])
# print('w2: ', w[0][1])

# print(reg.coef_)

# y_pred_2 = reg.predict(x_2)

# plt.plot(x, y, 'ro')
# plt.plot(x_2[:,0], y_pred_2)

# #gca = 그래프의 '축'을 설정
# axes = plt.gca()
# axes.set_xlim([0,11])
# axes.set_ylim([0,30])
# plt.show()


# #3차원 그래프, 3차 다항 회귀-polynomialFeatures 사용
# #np_c => 1차원 배열 두개를 col방향으로 나열해서 concatenation

# x_3 = np.c_[x, x**2, x**3]
# x_3


# from sklearn.preprocessing import PolynomialFeatures

# polynomial = PolynomialFeatures(degree=3, include_bias=False)
# x_3_poly = polynomial.fit_transform(x)

# reg = LinearRegression()
# reg.fit(x_3_poly, y)

# w0 = reg.intercept_
# w = reg.coef_

# print(w)

# print('w0: ', w0)
# print('w1: ', w[0][0])
# print('w2: ', w[0][1])
# print('w3: ', w[0][2])

# x_2 = np.array([2,4,8])
# x_2

# y_2 = (np.array([2,4,8])@w.reshape(-1,1)) + w0
# y_2

# print(w[0][2]*8 + w[0][1]*4 +w[0][0]*2 +7.2)
# y_pred_3 = reg.predict(x_3_poly)

# plt.plot(x, y, 'ro')
# plt.plot(x, y_pred_3)

# #gca= 그래프의 '축'을 설정
# axes = plt.gca()
# axes.set_xlim([0,11])
# axes.set_ylim([0,30]) #gca를 이용해 y의 범위를 0~30 으로 늘려준다.
# plt.show()

# x_new = np.arange(-5, 15, 0.01).reshape(-1,1)

# from sklearn.preprocessing import PolynomialFeatures
# polynomial = PolynomialFeatures(degree=3, include_bias=False)
# x_new_3 = polynomial.fit_transform(x_new)

# y_pred_3 = (x_new_3@w.reshape(-1,1))+w0

# plt.plot(x, y, 'ro')
# plt.plot(x_new, y_pred_3)

# axes = plt.gca()
# axes.set_xlim([0,11])
# axes.set_ylim([0,30])
# plt.show()


# #11/24
# #7차원 그래프 overfitting 시연
# from sklearn.linear_model import LinearRegression
# import numpy as np
# import matplotlib.pyplot as plt

# x=np.arange(1,11).reshape(10,1)
# y=np.array([7,8,7,13,16,15,19,23,18,21]).reshape(10,1)

# from sklearn.preprocessing import PolynomialFeatures

# polynomial = PolynomialFeatures(degree = 7, include_bias = False)
# x_7 = polynomial.fit_transform(x)
# x_7

# reg = LinearRegression(tol=1e-15)  #버전이 달라서 강의 노트와 다른 코드값을 넣음
# reg.fit(x_7, y)

# w0 = reg.intercept_
# w = reg.coef_

# print(w, "\n")

# print('w0: ', w0 )
# print('w1: ', w[0][0])
# print('w2: ', w[0][1])
# print('w3: ', w[0][2])
# print('w4: ', w[0][3])
# print('w5: ', w[0][4])
# print('w6: ', w[0][5])
# print('w7: ', w[0][6])

# #x=2일때의 값을 구해보자
# y_2 =(np.array([2,4,8,16,32,64,128])@w.reshape(-1,1))+w0
# y_2

# print(w[0][6]*128+w[0][5]*64+w[0][4]*32+w[0][3]*16+w[0][2]*8+w[0][1]*4+w[0][0]*2+w0)
# #coef_.reshape 를 알아 볼 수 있게 다시 표현
# print([ "{:0.3f}".format(x) for x in reg.coef_.reshape(-1,)])

# #w 값이 기형적으로 변하는 것을 볼 수 있다.
# #w와 intercept값을 이용해서 그래프를 새로 그려보자
# #그래프를 그릴 y값 구하기
# y_7 = (x_7@w.reshape(-1,1))+w0

# plt.plot(x, y, 'ro')
# plt.plot(x, y_7)

# #gca = 그래프의 '축'을 설정
# axes = plt.gca()
# axes.set_ylim([0,30])
# plt.show()

# #x값의 범위를 좁게해서 그래프를 연결되게 그려보자
# x_new = np.arange(1, 10.5, 0.01).reshape(-1, 1)

# polynomial = PolynomialFeatures(degree = 7, include_bias = False)
# x_new_7= polynomial.fit_transform(x_new)

# #그래프를 그릴 y 값 구하기
# y_7_new = (x_new_7 @reg.coef_.reshape(-1,1))+reg.intercept_

# plt.plot(x, y, 'ro')
# plt.plot(x_new, y_7_new)
# axes = plt.gca()
# axes.set_ylim([0,30])
# plt.show()

# #Ridge method 로 overfitting 완화
# from sklearn.linear_model import Ridge

# ridge = Ridge(alpha = 1.0) #수업에서는 람다

# ridge.fit(x_7, y)
# y_pred_ridge = ridge.predict(x_7)

# w0= ridge.intercept_
# #w=ridge.coef_
# w= ridge.coef_.reshape(1, -1)
# print(w, "\n")

# print('w0: ', w0 )
# print('w1: ', w[0][0])
# print('w2: ', w[0][1])
# print('w3: ', w[0][2])
# print('w4: ', w[0][3])
# print('w5: ', w[0][4])
# print('w6: ', w[0][5])
# print('w7: ', w[0][6])

# #coef_.reshape 를 알아볼 수 있게 다시 표현
# print([ "{:0.3f}".format(x) for x in ridge.coef_.reshape(-1,)])

# y_pred_ridge = ridge.predict(x_new_7)

# plt.plot(x, y, 'ro')
# plt.plot(x_new, y_pred_ridge)

# axes = plt.gca()
# axes.set_xlim([0,11])
# axes.set_ylim([0,30])
# plt.show()

# plt.figure(figsize=(13,7))

# plt.plot(x, y, 'ro')
# plt.plot(x_new, y_7_new)
# plt.plot(x_new, y_pred_ridge)

# plt. legend(['Original', 'Without Ridge', 'Ridge Regression'])

#  #gca = 그래프의 '축'을 설정
# axes = plt.gca()
# axes.set_xlim([0,30]) #gca를 이용해 y의 범위를 0~30으로 늘려준다
# plt.show()


# #11/26
# #Machine learning practice4
# #Boston Housing
# import numpy as np
# import pandas as pd
# import matplotlib.pyplot as plt

# from sklearn.datasets import fetch_openml
# from sklearn.preprocessing import PolynomialFeatures
# from sklearn.linear_model import LinearRegression, Ridge
# #0) Boston 데이터 불러오기 (openML)
# # - target 컬럼명은 'MEDV':집값
# boston = fetch_openml(name='boston', version=1, return_X_y=True)
# x_df = boston.data
# y_data = boston.target.to_numpy(dtype=float)

# print(x_df)
# print("원 특성 수;", x_df.shape[1], "행:", x_df.shape[0])

# #1) Extended features(mglearn 의 laod_extended_boston과 동일 컨셉)
# poly = PolynomialFeatures(degree=2, include_bias=False)
# x_data = poly.fit_transform(x_df, values)
# feature_names = poly.get_feature_names_out(x_df.columns)

# print("x data의 shape:", x_data.shape)
# print("y data shape:", y_data.shape)
# print(pd.DataFrame(x_data, columns=feature_names).head())

# #2) 셔플 및 3:1 분할
# N=x_data.shape[0]
# np.random.seed(3)
# idx = np.random.permutation(N)
# print("셔플 인덱스 길이:", len(idx))

# shuffle_x = x_data[idx]
# shuffle_y = y_data[idx]

# n = int(N*(3/4))
# x_train = shuffle_x[:n]
# y_train = shuffle_y[:n]
# x_test = shuffle_x[n:]
# y_test = shuffle_y[n:]

# print("x_train:", x_train.shape, "X-test", x_test.shape, "합:", x_train.shape[0] + x_test.shape[0])


# #2-1)  수동 표준화 (훈련 통계로만)
# x_mean = x_train.mean(axis=0)
# x_std = x_train.std(axis=0)
# x_std[x_std == 0] = 1.0

# x_train_s =(x_train - x_mean)/x_std
# x_test_s =(x_test - x_mean)/x_std

# #x_train_s: training 데이터 값들의 평균을 0, 표준 편차를 1로 만드는 작업
# #뒤에 각  feature에 대한 w 값들을 서로 비교할 수 있도록 하기 위함

# #3) OLS(Linear Regression)학습/평가 - 비표준화 공간
# reg = LinearRegression(tol=1e-15)
# reg.fit(x_train_s, y_train)
# y_pred = reg.predict(x_test)

# def MSE(real, predict):
#     return ((real - predict) ** 2).mean()

# def get_top_bottom(data, count):
#     idx_sorted = np.argsort(data)
#     top_idx = idx_sorted[-count:]
#     bottom_idx = idx_sorted[:count]
#     top_vals = [data[i] for i in top_idx]
#     bottom_vals = [data[i] for i in bottom_idx]
#     return top_vals, bottom_vals

# print("\n=== OLS (linearRegression) ===")
# print("Training R^2 score: {:0.2f}".format(reg.score(x_train, y_train)))
# print("Test R^2 score: {:0.2f}".format(reg.score(x_test, y_test)))
# print('Mean squared error: {:0.2f}'.format(MSE(y_test, y_pred)))

# w=reg.coef_
# top_3_idx = np.argsort(w)[-3:]
# bottom_3_idx = np.argsort(w)[:3]
# print("OLS 가장 높은 w 3개 =>", ["{:0.2f}".format(w[i]) for i in top_3_idx])
# print("OLS 가장 낮은 w 3개 =>", ["{:0.2f}".format(w[i]) for i in bottom_3_idx])

# #4)Ridge (lambda--> alpha = 0.1, 0.5, 1, 10) -수동 표준화 사용
# ridge00 = Ridge(alpha=0.0).fit(x_train_s, y_train)
# ridge005 = Ridge(alpha=0.05).fit(x_train_s, y_train)
# ridge01 = Ridge(alpha=0.1).fit(x_train_s, y_train)
# ridge05 = Ridge(alpha=0.5).fit(x_train_s, y_train)
# ridge1 = Ridge(alpha=1.0).fit(x_train_s, y_train)
# ridge10 = Ridge(alpha=10.0).fit(x_train_s, y_train)

# def report_ridge(name, model):
#     pred = model.predict(x_train_s)
#     print(f"[alpha={name}] Training R^2: {model.score(x_train_s, y_train):0.2f} |"
#           f"Test R^2: {model.score(x_test_s, y_test):0.2f} |"
#           f"MSE: {MSE(y_test, pred):0.2f}")


# print("\n lambda 값에 대한 trian-test R^2, MSE값")
# report_ridge("0.0", ridge00)
# report_ridge("0.05", ridge005)
# report_ridge("0.1", ridge01)
# report_ridge("0.5", ridge05)
# report_ridge("1.0", ridge1)
# report_ridge("10.0", ridge10)


# #5) alpha 스윕(0.1~10.0 까지 0.1간격)
# alpha = [i/10 for i in range(0, 101)]
# train_score, test_score = [], []

# for a in alpha:
#     m = Ridge(alpha=a)
#     m.fit(x_train_s, y_train)
#     train_score.append(m.score(x_train_s, y_train))
#     test_score.append(m.score(x_test_s, y_test))

# plt.figure()
# plt.grid(linestyle='--')
# plt.plot(alpha, train_score, label="Train Score")
# plt.plot(alpha, test_score, label="Test Score")
# plt.title("Ridge Score(Boston, degree=2,manual standardization)")
# plt.legend(loc='best')
# plt.xlabel("alpha")
# plt.ylabel("R^2 Score")
# plt.ylim(0,1)
# plt.show()

# # 6) 계수 크기 비교(표준화 공간 계수)
# coef_ridge01 = ridge01.coef_
# coef_ridge05 = ridge05.coef_
# coef_ridge1 = ridge1.coef_
# coef_ridge10 = ridge10.coef_

# #공정 비교용 OLS도 표준화 공간에서 다시 학습
# reg_std = LinearRegression().fit(x_train_s, y_train)
# w_std = reg_std.coef_

# #reg_std, w_std: 모든 feature값들이 다르기 때문에 각 feature의 평균을 0, 표준 편차를 1로 힘
# #그렇게 함으로써 각 feature에 대한 w값들을 서로 비교할 수 있도록 하는 작업

# plt.figure(figsize=(13,7))
# plt.plot(w,          'p', label="OLS (no scaling)") #비표준화 공간
# plt.plot(w_std,      'x', label="OLS (std space)") #표준화 공간
# plt.plot(coef_ridge01,'.', label="Ridge alpha=0.1 (std)")
# plt.plot(coef_ridge05,'v', label="Ridge alpha=0.5 (std)")
# plt.plot(coef_ridge1,'o', label="Ridge alpha=1.0 (std)")
# plt.plot(coef_ridge10,'P', label="Ridge alpha=10 (std)")

# #다양한 계수들을 하나로 모아 범위 산정
# stacked = np.concatenate([w, w_std, coef_ridge01, coef_ridge05, coef_ridge1, coef_ridge10])
# max_abs = np.max(np.abs(stacked))
# plt.ylim(-1.1*max_abs, 1.1*max_abs)

# plt.legend(loc = 'center', bbox_to_anchor=(1.2, 05))
# plt.ylabel("w values")
# plt.title("Coefficient Comparison (Boston, degree=2, std space)")
# plt.tight_layout()
# plt.show()



# #12/01
# import numpy as np
# import matplotlib.pyplot as plt
# from sklearn.preprocessing import StandardScaler
# from sklearn.linear_model import LogisticRegression

# #x represents the size of a tumor in centimeters.
# x = np.array([3.78, 2.44, 2.09, 0.14, 1.72, 1.65, 4.92, 4.37, 4.96, 4.52, 3.69, 5.88]).reshape(-1,1)

# #y represents whether or not the tumor is cancerous (0 for "No", 1 for "Yes").
# y = np.array([0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1])

# #Standardize the feature
# scaler = StandardScaler()
# x_scaled = scaler.fit_transform(x)

# #Train logistic regression on single feature
# logreg = LogisticRegression(solver='lbfgs', max_iter=1000, c= 1000)
# logreg.fit(x_scaled, y)

# #Generate prediction probabilities for plotting
# x_range = np.linspace(x_scaled.min(), x_scaled.max(), 100).reshape(-1,1)
# y_prob = logreg.predict_proba(x_range)[:, 1] #probabilities for class 1

# #Plot the data points and logistic regression curve
# plt.scatter(x_scaled, y, label='Data points', alpha=0.7)
# plt.plot(x_range, y_prob,  color='red', label='Logistic Regression', linewidth=2)
# plt.ylabel('Cancer (1) or Not (0)', fontsize=12)
# plt.xlabel('Tumor Size (scaled)', fontsize=12)
# plt.title('Logistic Regression Predictions', fontsize=14)
# plt.legend()
# plt.show()

# #Predict if tumor is cancerous where the size is 3.46cm
# size_to_predict = np.array([3.46]).reshape(-1,1)
# size_to_predict_scaled = scaler.transform(size_to_predict)
# predicted = logreg.predict(size_to_predict_scaled)
# print(f"Prediction for tumor size 3.46 cm: {predicted[0]} (0=Not Cancerous, 1=Cancerous)")

# #2.Wisconsin Breast cancer data from Scikit-learn
# import numpy as np
# import matplotlib.pyplot as plt
# import pandas as pd

# from sklearn.datasets import load_breast_cancer
# from sklearn.linear_model import LinearRegression
# from sklearn.model_selection import train_test_split
# from sklearn.preprocessing import StandardScaler

# #1 Load the breast cancer dataset
# br_cancer = load_breast_cancer()

# print(br_cancer['DESCR'])
# print(br_cancer.feature_names)
# print(br_cancer.target_names)

# # 2.Convert data to pandas DataFrame
# x = pd.DataFrame(
#     br_cancer.data,
#     columns=br_cancer.feature_names
# )
# #Target 변경: malignant =1, bengin = 0(1이 악성, 0이 양성)
# y = pd.Series(1 - br_cancer.target)


# print(x.head())

# #3. Split data into train and test stes
# x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.3, random_state=1234, stratify=y)

# #4.Scale the data (30 features)
# scaler = StandardScaler()

# x_train_scaled = scaler.fit_transform(x_train)
# x_test_scaled = scaler.transform(x_test)

# # Figure 1: Original data
# plt.figure()
# plt.scatter(x['worst concave points'], y, alpha=0.5, label='Data points')
# plt.ylabel('malignant (1) or benign (0)', fontsize=12)
# plt.xlabel('worst concave points', fontsize=12)
# plt.title('Breast Cancer Diagnosis vs. Worst Concave Points')

# plt.yticks([0, 1])
# plt.legend()
# plt.grid(alpha=0.3)
# plt.show()


# # Figure 2: Sigmoid function
# def sigmoid(x):
#     return 1 / (1 + np.exp(-x))

# x_sigmoid = np.arange(-10., 10., 0.2)
# sig = sigmoid(x_sigmoid)

# plt.figure()
# plt.plot(x_sigmoid, sig)

# plt.title('Sigmoid Function')
# plt.axhline(0.5, color='gray', linestyle='--')
# plt.axvline(0, color='gray', linestyle='--')
# plt.grid(alpha=0.3)
# plt.show()


# # 5. Logistic regression model
# model = LogisticRegression(solver='lbfgs', max_iter=1000).fit(x_train_scaled, y_train)
# # 'lbfgs'는 "Limited-memory Broyden-Fletcher-Goldfarb-Shanno (L-BFGS)" 알고리즘
# # 효율적이고 대규모 데이터셋에서도 빠르게 동작하는 알고리즘. 기본적으로 사용되는 옵션 중 하나
# # x_train 데이터는 StandardScaler를 사용해 정규화(평균 0, 표준편차 1로 변환)됨

# # Define X and y
# X = x[['worst concave points']].values  # Select feature and reshape
# y = y

# # Scale X
# X_scaled = scaler.fit_transform(X)

# # Train logistic regression on single feature
# logreg = LogisticRegression(C=1000, max_iter=1000)
# logreg.fit(X_scaled, y)

# # Create example DataFrame
# example_df = pd.DataFrame({
#     'worst_concave_points': X.flatten(),
#     'diagnosis': y
# })
# # X.flatten()을 통해 'worst_concave_points' 데이터를 1차원 배열로 변환

# # Add logistic regression predictions
# example_df['logistic_preds'] = logreg.predict_proba(X_scaled)[:, 1]  # Extract probabilities for class 1
# example_df = example_df.sort_values(by='worst_concave_points')
# # sort_values를 통해 'worst_concave_points' 데이터를 오름차순으로 정렬


# # 6. Plot logistic regression predictions
# plt.scatter(example_df['worst_concave_points'], example_df['diagnosis'], label='Data points')
# plt.plot(example_df['worst_concave_points'], example_df['logistic_preds'], color='red', label='Logistic Regression')
# plt.ylabel('malignant (1) or benign (0)', fontsize=12)
# plt.xlabel('worst concave points', fontsize=12)
# plt.title('Logistic Regression Predictions')
# plt.legend()
# plt.show()

# # 학습된 모델로 예측값 생성
# y_pred = model.predict(x_test_scaled)  # 테스트 데이터에 대한 클래스 예측

# # 모델의 정확도 평가
# accuracy = model.score(x_test_scaled, y_test)  # 정확도 계산
# print(f"Model accuracy: {accuracy:.2f}")




