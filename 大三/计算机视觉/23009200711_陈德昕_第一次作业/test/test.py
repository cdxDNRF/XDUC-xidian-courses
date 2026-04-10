import numpy as np
import cv2
def conv(img,kernel,padding):#卷积
    h, w=img.shape #numpy先返回的是高度
    img_pad = np.pad(img,(padding,padding))#默认填充0
    res = np.zeros((h,w))
    kernel = np.flip(kernel)
    kernel_size = kernel.shape[0]
    for i in range(h):
        for j in range(w):
            res[i,j]=np.sum(img_pad[i:i+kernel_size,j:j+kernel_size]*kernel)
            if res[i,j]<0:
                res[i,j]=-res[i,j]
            if res[i,j]>255:
                res[i,j]=255
    res=res.astype(np.uint8) #主要用于解决浮点数的问题
    return res

def nonemaxrestrain(img):#非极大值抑制
    # 获取梯度幅值与方向(这里采用sobel算子进行运算
    img,_,angle,_ = Sobel(img)
    h,w = img.shape
    new_img = np.copy(img)
    for i in range(1,h-1):
        for j in range(1,w-1):
            if(img[i,j]==0):
                new_img[i,j]=0
            else:
                #分别求四个方向的梯度，看一下梯度值属于哪一个范围
                if((angle[i][j]<=22.5 and angle[i][j]>=0) or (angle[i][j]>=337.5)):
                    im1=new_img[i][j - 1]
                    im2=new_img[i][j + 1]
                elif((angle[i][j]<=67.5 and angle[i][j]>22.5)\
                     or (angle[i][j]<=337.5 and angle[i][j]>=292.5)):
                    im1 = new_img[i-1][j + 1]
                    im2 = new_img[i+1][j - 1]
                elif((angle[i][j]<=112.5 and angle[i][j]>67.5)\
                     or (angle[i][j]<=292.5 and angle[i][j]>=247.5)):
                    im1 = new_img[i - 1][j]
                    im2 = new_img[i + 1][j]
                elif((angle[i][j]<=157.5 and angle[i][j]>112.5) \
                     or (angle[i][j]<=247.5 and angle[i][j]>=202.5)):
                    im1 = new_img[i - 1][j - 1]
                    im2 = new_img[i + 1][j + 1]
                else:
                    im1 = new_img[i][j - 1]
                    im2 = new_img[i][j + 1]
                if new_img[i][j]<im1 or new_img[i][j]<im2:
                    new_img[i][j]=0
    return new_img

def concat_log(img,thl,thh):#连接与滞后阈值化
    h,w = img.shape
    new_img = np.zeros([h,w],dtype=np.uint8)
    for i in range(1,h-1):
        for j in range(1,w-1):
            if img[i][j]<thl:
                new_img[i][j]=0
            elif img[i][j]>thh:
                new_img[i][j]=255
            else:
                if img[i-1][j] >thh or img[i+1][j]>thh or img[i][j-1]>thh\
                        or img[i][j+1]>thh or img[i-1][j-1]>thh or img[i+1][j+1]>thh\
                    or img[i-1][j+1]>thh or img[i+1][j-1]>thh:
                    new_img[i][j] = 255
    return new_img

def Sobel(img):
    #定义卷积核
    matrix_x = np.array([
        [-1, 0, 1],
        [-2, 0, 2],
        [-1, 0, 1]
    ])
    matrix_y = np.array([
        [-1, -2, -1],
        [0, 0, 0],
        [1, 2, 1]
    ])
    sobel_x = conv(img,matrix_x,1)
    sobel_y = conv(img,matrix_y,1)
    #获取x,y梯度,幅值与梯度角
    gradient=(sobel_x,sobel_y)
    sobel_x = sobel_x.astype(float)
    sobel_y = sobel_y.astype(float)
    angle=np.degrees(np.arctan2(sobel_y,sobel_x))
    img = np.add(sobel_x/2,sobel_y/2)
    img = img.astype(np.uint8)
    for i in range(angle.shape[0]):
        for j in range(angle.shape[1]):
            if(angle[i][j]<0):
                angle[i][j]+=360
    magnitude=img
    return img,gradient,angle,magnitude

def Canny(img,thl,thh):
    #高斯滤波
    #选用5*5 sigma=1 的卷积核
    matrix = np.array([
        [0.003, 0.013, 0.022, 0.013, 0.003],
        [0.013, 0.059, 0.097, 0.059, 0.013],
        [0.022, 0.097, 0.159, 0.097, 0.022],
        [0.013, 0.059, 0.097, 0.059, 0.013],
        [0.003, 0.013, 0.022, 0.013, 0.003],
    ])
    img = conv(img,matrix,2)
    #非极大值抑制
    img = nonemaxrestrain(img)
    #连接与滞后阈值化
    img = concat_log(img,thl,thh)#依次传入低高阈值
    return img

# 读入图像并进行灰度处理
# img=cv2.imread('./Monalisa.jpg')
# img=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
# img = cv2.resize(img, (420,500))
# matrix_x = np.array([
#         [-1, 0, 1],
#         [-2, 0, 2],
#         [-1, 0, 1]
#     ])
# matrix_y = np.array([
#         [-1, -2, -1],
#         [0, 0, 0],
#         [1, 2, 1]
#     ])
# # cv2.imshow('result',img)
# sobelxy,_,_,_=Sobel(img)
# cv2.imshow('con',sobelxy)
# img = Canny(img,15,50)
# img = Canny(img,50,100)
# cv2.imshow('1',img)
# cv2.waitKey(0)
# cv2.destroyAllWindows()