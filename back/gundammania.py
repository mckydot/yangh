# animal = "고양이"
# name = "나오하"
# age = 1
# hobby = "낮잠"
# is_child = age <= 2

# print("우리집 "+animal+" 이름은 "+name+"예요")
# print(name + "는 "+str(age)+"살이고, "+hobby+"을 좋아해요")
# print(name,"는 ",age,"살이고, ",hobby,"을 좋아해요") 
# #,를 통해 str없이 문자형을 출력할 수 있지만, 확정적으로 띄어쓰기가 된다는 단점이 있다.
# print(name + "는 어린가요? " +str(is_child))

# #문제 1

# station = "사당"

# print(station+"행 열차가 들어오고 있습니다.")

# station = "신도림"
# print(station+"행 열차가 들어오고 있습니다.")

# station = "인천공항"
# print(station+"행 열차가 들어오고 있습니다.")

# # / = 나누기
# # // = 몫
# # % = 나머지

# print(4 == 4)
# print(4 != 4)

# print((0 < 3) and (3 < 5))
# print((0 < 3) & (3 < 5))

# print((0 < 3) or (3 > 5))
# print((0 < 3) | (3 > 5))

# number = 2
# number += 4
# #number = number + 4
# print(number)
# number **= 2
# print(number)
# number //= 2
# print(number)

# print(abs(-5)) #절댓값
# print(pow(4, 2)) #4의 2제곱
# print(max(14, 2)) #최댓값
# print(min(14, 2)) #최솟값
# print(round(3.32)) #반올림
# print(round(4.89)) 

# from math import*
# print(floor(3.14)) #내림
# print(ceil(3.14)) #올림
# print(int(sqrt(16))) #제곱근

# from random import*
# print(int(random()*10))
# print(int(random()*10)+1)
# print(" ")
# print(randrange(1,10)) #1~10 미만까지
# print(randint(1, 10)) #1~10 이하까지

from random import *
day = randint(4, 28)
print("오프라인 스터디 모임 날짜는 매월 " +str(day)+"일로 결정되었습니다")