import turtle
import random


#

#키랑 합칠 변수수수수퍼노바
'''
def dnl():
    qkffhfksxm.setheading(90)
    qkffhfksxm.forward(3.141592)

def dkfo():
    qkffhfksxm.setheading(270)
    qkffhfksxm.forward(3.141592)

def dhfms():
    qkffhfksxm.setheading(0)
    qkffhfksxm.forward(3.141592)
    '''

#거북이속도
spppp = 9.9
#먹이 속도
cnfkr =19.9
#크기추가
tn = 1
#히트박스
hit = 20

#거북이
qkffhfksxm = turtle.Turtle()
qkffhfksxm.shape('turtle')
qkffhfksxm.penup()
qkffhfksxm.shapesize(tn)

def dnl():
    qkffhfksxm.sety(qkffhfksxm.position()[1]+spppp)
def dkfo():
    qkffhfksxm.sety(qkffhfksxm.position()[1]-spppp)
def dhfms():
    qkffhfksxm.setx(qkffhfksxm.position()[0]+spppp)
def dhls():
    qkffhfksxm.setx(qkffhfksxm.position()[0]-spppp)


#화면
screen = turtle.Screen()

h = screen.window_height()
w = screen.window_width()

screen.onkeypress(dnl,'w')
screen.onkeypress(dkfo,'s')
screen.onkeypress(dhls,'a')
screen.onkeypress(dhfms,'d')
screen.listen()


#먹이

qosekf = turtle.Turtle()




qosekf.penup()
qosekf.shape('circle')

#밥 위치 초기화 하는 함수
def qosekf_where():
    qosekf.speed(0)
    qosekf.sety(h/2 +10)
    qosekf.setx(random.randint(-(w/2), w/2))
    qosekf.speed(1)

qosekf_where()



#타이머
def dkanrjsk():
    global tn
    global hit
    global cnfkr

    #밥이 나오는 위치
    qosekf.sety(qosekf.position()[1]-cnfkr)

    #밥이 바닥에 닿았을때
    if qosekf.position()[1] < -h/2:
        qosekf_where()
        

    #거북이가 밥먹었을때
    if qkffhfksxm.distance(qosekf) < hit:
        tn += 1
        hit += 6.7
        cnfkr += 1
        qkffhfksxm.shapesize(tn)
        qosekf_where()

    screen.ontimer(dkanrjsk, 222.2)
    




screen.ontimer(dkanrjsk, 444.4)


