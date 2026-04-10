import turtle as t, datetime as d,time

def drawGap(): #绘制数码管间隔
    t.penup()
    t.fd(5)
def drawLine(draw):   #绘制单段数码管
    drawGap()
    t.pd() if draw else t.pu()
    t.fd(40)
    drawGap()
    t.right(90)
def drawDigit(di): #根据数字绘制七段数码管
    drawLine(True) if di in [2,3,4,5,6,8,9] else drawLine(False)
    drawLine(True) if di in [0,1,3,4,5,6,7,8,9] else drawLine(False)
    drawLine(True) if di in [0,2,3,5,6,8,9] else drawLine(False)
    drawLine(True) if di in [0,2,6,8] else drawLine(False)
    t.left(90)
    drawLine(True) if di in [0,4,5,6,8,9] else drawLine(False)
    drawLine(True) if di in [0,2,3,5,6,7,8,9] else drawLine(False)
    drawLine(True) if di in [0,1,2,3,4,7,8,9] else drawLine(False)
    t.left(180)
    t.pu()
    t.fd(20)
def drawDate(date):
    t.pencolor("seagreen")
    for i in date:
        if i == '-':
            t.write('年',font=("微软雅黑", 18, "normal"))
            t.pencolor("teal")
            t.fd(40)
        elif i == '=':
            t.write('月',font=("微软雅黑", 18, "bold"))#加粗
            t.pencolor("palevioletred")
            t.fd(40)
        elif i == '+':
            t.write('日',font=("微软雅黑", 18, "italic"))#斜体
        else:
            drawDigit(eval(i))
def main():
    t.setup(800, 350, 200, 200)
    t.pu()
    t.fd(-350)
    t.pensize(5)  
    drawDate(d.datetime.now().strftime('%Y-%m=%d+'))
    #strftime表示按我们所需要的的形式
    # %y两位数的年份表示(00-99)
    # %Y四位数的年份表示(000-9999)
    # %m月份(01-12)
    # %d月内中的一天(0-31)
    t.hideturtle()
main()
t.done()
