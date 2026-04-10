import cv2
import utils
import numpy as np

#读入图片并缩放到合适的大小
im1 = cv2.imread('XD1.png')
im2 = cv2.imread('XD2.png')
#测试用（为了减少运行时间）
im1 = cv2.resize(im1,(281,374))
im2 = cv2.resize(im2,(281,374))
#图片更大但是耗时仅供展示用
# im1 = cv2.resize(im1,(562,748))
# im2 = cv2.resize(im2,(562,748))

# （1）基于图像特征点提取的相关内容，选择相关特征点匹配算法 SIFT 完成特征点提取
keyPoints1, discriptors1 =  utils.SIFT(im1)
keyPoints2, discriptors2 =  utils.SIFT(im2)
# （2）利用 RANSAC 算法实现特征点匹配
_,_,wrapp = utils.RANSAC(keyPoints1,keyPoints2,im1,im2)
# （3） 利用图像几何变换算法实现图像变换和拼接
# 使用转换矩阵将两个图像拼接在一起
res = utils.transform_concatenation(im1,im2,wrapp)
# 显示图像
#首先显示未拼接前的图像
im = np.hstack((im1,im2))
cv2.imshow('original', im)
#显示拼接处理后的结果
cv2.imshow('result',res)

cv2.waitKey(0)
cv2.destroyAllWindows()
