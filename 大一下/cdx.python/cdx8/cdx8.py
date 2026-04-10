def add():
    name,tel,email,work_add=input('请输入您要添加的通讯人信息，以空格分开\n').split()
    contacts.append({'姓名':name,'电话':tel,'电子邮箱':email,'工作单位':work_add})
def lookfor(name):
    for d in contacts:
        if d['姓名']==name:
            return d
    else: print('查无此人')
def delect():
    name=input('请输入要删除人的姓名\n')
    contacts.remove(lookfor(name))
def inquire():
    name=input('请输入需要查询的人的姓名\n')
    print(lookfor(name))
def outputall():
    for d in contacts:
        print(d)
contacts=[]  
while(1):
    print('请输入您所需要的功能\n1：添加通讯人 2:删除通讯人 3：查询通讯人 4：输出所有人信息 5：退出\n')
    cmd=input()
    if cmd=='1': add()
    elif cmd=='2': delect()
    elif cmd=='3': inquire()
    elif cmd=='4': outputall()
    elif cmd=='5': break
    else :print('输入错误\n')