import cv2
import numpy as np
import matplotlib.pyplot as plt
import test

# 读入图像并进行灰度处理
img = cv2.imread('./Yunara.jpg')
img = cv2.cvtColor(img,cv2.COLOR_BGR2RGB)
img = cv2.resize(img,(520,600))
img_origin=np.copy(img)
img=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
# 分别使用Sobel和Canny进行处理
img_sobel, gradient, angle, magnitude=test.Sobel(img)
print('Gradient:\nsoblex = \n',gradient[0])
print('sobely = \n',gradient[1])
print('Magnitude = \n',magnitude)
print('Angle = \n',angle)
img_canny =test.Canny(img,15,60)

# #使用matpolib绘制图像
# figure = plt.figure(figsize=(420,500))#显示图片为合适大小
# #绘制原图像
# fig1 = figure.add_subplot(131)
# fig1.imshow(img_origin)
# fig1.set_title('original')
# fig1.axis('off')
# #绘制Sobel算子处理后的图像
# fig2 = figure.add_subplot(132)
# fig2.imshow(img_sobel,'gray')
# fig2.set_title('Sobel')
# fig2.axis('off')
# #绘制Canny算子处理后的图像
# fig3 = figure.add_subplot(133)
# fig3.imshow(img_canny,'gray')
# fig3.set_title('Canny')
# fig3.axis('off')
# plt.show()

#使用opencv的imshow方法显示
# 添加标题
title1 = 'original'
title2 = 'Sobel'
title3 = 'Canny'
# 在图像上添加标题
font = cv2.FONT_HERSHEY_SIMPLEX
font_scale = 0.5
font_thickness = 2
font_color = (255, 0, 0) #红色
cv2.putText(img_origin, title1, (10, 30), font, font_scale, font_color, font_thickness, cv2.LINE_AA)
cv2.putText(img_sobel, title2, (10, 30), font, font_scale, font_color, font_thickness, cv2.LINE_AA)
cv2.putText(img_canny, title3, (10, 30), font, font_scale, font_color, font_thickness, cv2.LINE_AA)
# 水平堆叠图像
stacked_images = np.hstack((cv2.cvtColor(img_origin, cv2.COLOR_RGB2BGR), cv2.cvtColor(img_sobel, cv2.COLOR_GRAY2BGR), cv2.cvtColor(img_canny, cv2.COLOR_GRAY2BGR)))
# 显示图像
cv2.imshow('Results', stacked_images)

# 保持显示结果并结束程序
cv2.waitKey(0)
cv2.destroyAllWindows()