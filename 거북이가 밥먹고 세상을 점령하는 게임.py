import turtle
import random
from PIL import Image

#게코지원봇 이미지
rpzh = Image.open("pic/gekkobot.png")
rpzh.save("pic/gekkobot.gif")

#밥게코의
tmvkdlzm = Image.open("pic/gekkofood.png")
tmvkdlzm.save("pic/gekkofood.gif")

#배경
sunset = Image.open("pic/sonset.png")
sunset = sunset.resize((800,800))
sunset.save("pic/sonset.gif")

#화면
screen = turtle.Screen()

screen.bgpic("pic/sonset.gif")

h = screen.window_height()
w = screen.window_width()

#지원봇 크기 조절
gekko_wh = 609
gekko_ww = 468

wnfdla = 0.09

gekko_h = int(gekko_wh * wnfdla)
gekko_w = int(gekko_ww * wnfdla)

#스파이크 크기조절
sp_wh = 350
sp_ww = 383

sp = 0.09

sp_h = int(sp_wh * sp)
sp_w = int(sp_ww * sp)



#거북이속도
spppp = 10
#먹이 속도
cnfkr =20
#크기추가
tn = 3
#히트박스
hit = 50

#거북이
qkffhfksxm = turtle.Turtle()
#게코 이미지 넣기
rpzh2 = rpzh.resize((gekko_h,gekko_w))
rpzh2.save("pic/gekkobot_bigger.gif")
screen.addshape("pic/gekkobot_bigger.gif")
qkffhfksxm.shape("pic/gekkobot_bigger.gif")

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





#먹이
#밥 이미지
qosekf = turtle.Turtle()
qosekf.penup()
tmvkdlzm = tmvkdlzm.resize((sp_h,sp_w))
tmvkdlzm.save("pic/gekkofood.gif")
screen.addshape("pic/gekkofood.gif")
qosekf.shape('pic/gekkofood.gif')

#밥 위치 초기화 하는 함수
def qosekf_where():
    qosekf.speed(0)
    qosekf.sety(h/2 +10)
    qosekf.setx(random.randint(int(-(w/2)), int(w/2)))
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
#게코 이미지 커지는 부분
        global rpzh

        rpzh2 = rpzh.resize((gekko_h + cnfkr,gekko_w + cnfkr))
        rpzh2.save("pic/gekkobot_bigger.gif")
        screen.addshape("pic/gekkobot_bigger.gif")
        qkffhfksxm.shape("pic/gekkobot_bigger.gif")

        tn += 1
        hit += 10
        cnfkr += 7
        qkffhfksxm.shapesize(tn)
        qosekf_where()

    screen.ontimer(dkanrjsk, 1)
    




screen.ontimer(dkanrjsk, 444)

screen.onkeypress(dnl,'w')
screen.onkeypress(dkfo,'s')
screen.onkeypress(dhls,'a')
screen.onkeypress(dhfms,'d')
screen.listen()

turtle.done()
