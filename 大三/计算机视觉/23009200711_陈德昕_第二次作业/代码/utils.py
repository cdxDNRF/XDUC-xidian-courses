import math
from random import random

import cv2
import numpy as np
from PIL import Image
from matplotlib import pyplot as plt


def conv(img,kernel,padding):#卷积
    result = None
    # kernel = np.flip(kernel)#高斯核本身对称(卷积结果等于原矩阵)所以不用卷积可以节省运算量
    kernel_size = kernel.shape[0]
    if len(img.shape)==3:
        for o in range(3):
            h, w ,_ = img.shape  # numpy先返回的是高度
            img_pad = np.pad(img[:,:,o], (padding, padding))  # 默认填充0
            res = np.zeros((h, w))
            temp=[]
            for i in range(h):
                for j in range(w):
                    res[i,j]=np.sum(img_pad[i:i+kernel_size,j:j+kernel_size]*kernel)
                    if res[i,j]<0:
                        res[i,j]=-res[i,j]
                    if res[i,j]>255:
                        res[i,j]=255
            temp.append(res)
        temp = tuple(temp)
        result = np.dstack(temp)
    elif len(img.shape)==2:
        h, w = img.shape  # numpy先返回的是高度
        img_pad = np.pad(img, (padding, padding))  # 默认填充0
        res = np.zeros((h, w))
        for i in range(h):
            for j in range(w):
                res[i, j] = np.sum(img_pad[i:i + kernel_size, j:j + kernel_size] * kernel)
                if res[i, j] < 0:
                    res[i, j] = -res[i, j]
                if res[i, j] > 255:
                    res[i, j] = 255
        result = res
    return result

def GuassianKernel(sigma, size):#sigma: 标准差 size: 高斯核大小
    # 生成二维高斯的x,y坐标（x,y是坐标带入公式中求出来的才是高斯矩阵的值！！！）并且要明白
    # 高斯矩阵计算的xy坐标是以中心为0,0向右向下为正方向！！！
    temp = [t - (size // 2) for t in range(size)]
    Ax = []
    for i in range(size):
        Ax.append(temp)
    GaussKernl_x = np.array(Ax)#生成二维高斯的x矩阵
    GaussKernl_Y = GaussKernl_x.T# 生成二维高斯的y矩阵
    temp = 2 * sigma * sigma
    result = (1.0 / (temp * np.pi)) * np.exp(-(GaussKernl_x ** 2 + GaussKernl_Y ** 2) / temp)  # 二维高斯公式
    Z = result.sum()  # 计算归一化系数
    result = (1 / Z) * result
    return result

def undersampling(img,step):
    return img[::step, ::step]

def DoGP(img,sigma0,n):#差分高斯金字塔，n表示有几张用于提取特征
    h, w = img.shape[:2]
    Octave = int(np.log2(min(h, w)))- 3
    S = 4 #至少4层才能保证最后提取特征时有1层可以使用
    k = 2 ** (1.0 / n)
    sigma = [[(k ** s) * sigma0 * (1 << o) for s in range(S)] for o in range(Octave)]
    # sample = [ undersampling(img, 1 << o) for o in range(Octave)]  # 下采样取图片作为该层的输入
    sample = np.copy(img)
    Guass_Pyramid = []
    for i in range(Octave):
        Guass_Pyramid.append([])  # 加入1维空数组
        for j in range(S):
            kernel_size = int(6*sigma[i][j] + 1)
            if kernel_size % 2 == 0:  # 高斯核必须是奇数
                kernel_size += 1
            Guass_Pyramid[-1].append(
                conv(sample,GuassianKernel(sigma[i][j], kernel_size),kernel_size//2)
            )  # 在第i层添加第j张 经过高斯卷积的 该图片四周扩展 5//2=2 用于高斯卷积
        sample = undersampling(sample, 1 << i+1)
    DoG_Pyramid = [[Guass_Pyramid[o][s + 1] - Guass_Pyramid[o][s] for s in
                    range(S - 1)] for o in range(Octave)]  # 每一层中 上一张减去下一张得到高斯核

    return DoG_Pyramid, Guass_Pyramid, Octave

def adjustLocalExtrem(DoG, o, s, x, y, T, gama, sigma, n, SIFT_FIXPT_SCALE):
    steps = 5 #迭代寻找极值点的次数
    border = 5 # 在图像边缘处由于受到图像畸变的影响所以在检测到离图像边缘较近的地方时就放弃检测
    point = []
    img_scale = 1.0 / (255 * SIFT_FIXPT_SCALE)
    deriv_scale = img_scale * 0.5
    second_deriv_scale = img_scale
    cross_deriv_scale = img_scale * 0.25
    img = DoG[o][s]
    i = 0
    while i < steps:
        if s < 1 or s > n or y < border or y >= img.shape[1] - border or x < border or x >= \
                img.shape[0] - border:
            return None, None, None, None
        img = DoG[o][s]
        prev = DoG[o][s - 1]
        next = DoG[o][s + 1]
        dD = [(img[x, y + 1] - img[x, y - 1]) * deriv_scale,
              (img[x + 1, y] - img[x - 1, y]) * deriv_scale,
              (next[x, y] - prev[x, y]) * deriv_scale]
        v2 = img[x, y] * 2
        dxx = (img[x, y + 1] + img[x, y - 1] - v2) * second_deriv_scale
        dyy = (img[x + 1, y] + img[x - 1, y] - v2) * second_deriv_scale
        dss = (next[x, y] + prev[x, y] - v2) * second_deriv_scale
        dxy = (img[x + 1, y + 1] - img[x + 1, y - 1] - img[x - 1, y + 1] + img[x - 1, y - 1]) * cross_deriv_scale
        dxs = (next[x, y + 1] - next[x, y - 1] - prev[x, y + 1] + prev[x, y - 1]) * cross_deriv_scale
        dys = (next[x + 1, y] - next[x - 1, y] - prev[x + 1, y] + prev[x - 1, y]) * cross_deriv_scale
        H = [[dxx, dxy, dxs],
             [dxy, dyy, dys],
             [dxs, dys, dss]]
        X = np.matmul(np.linalg.pinv(np.array(H)), np.array(dD))
        xi = -X[2] #分别代表尺度,y,x上的变化量
        xr = -X[1]
        xc = -X[0]
        if np.abs(xi) < 0.6 and np.abs(xr) < 0.6 and np.abs(xc) < 0.6:#只是一个阈值，表示小于0.5就可以不用迭代了
            break
        y += int(np.round(xc))
        x += int(np.round(xr))
        s += int(np.round(xi))
        i += 1
    if i >= steps:
        return None, x, y, s
    if s < 1 or s > n or y < border or y >= img.shape[1] - border or x < border or x >= img.shape[0] - border:
        return None, None, None, None
    t = (np.array(dD)).dot(np.array([xc, xr, xi]))
    contr = img[x, y]  + t * 0.5
    # 确定极值点位置第四步：舍去低对比度的点
    if np.abs(contr.any()) * n < T/4:
        print(np.abs(contr) * n)
        return None, x, y, s
    # 确定极值点位置第五步：边缘效应的去除。 利用Hessian矩阵的迹和行列式计算主曲率的比值
    tr = dxx + dyy
    det = dxx * dyy - dxy * dxy
    if det <= 0 or tr * tr * gama >= (gama + 1) * (gama + 1) * det:
        return None, x, y, s
    point.append((x + xr) * (1 << o))
    point.append((y + xc) * (1 << o))
    point.append(o + (s << 8) + (int(np.round((xi + 0.5)) * 255) << 16))
    point.append(sigma * np.power(2.0, (s + xi) / n) * (1 << o) * 2)
    return point, x, y, s

def GetMainDirection(img, r, c, radius, sigma, BinNum):
    expf_scale = -1.0 / (2.0 * sigma * sigma)
    X = []
    Y = []
    W = []
    temphist = []
    for i in range(BinNum):
        temphist.append(0.0)
    # 图像梯度直方图统计的像素范围
    k = 0
    for i in range(-radius, radius + 1):
        y = r + i
        if y <= 0 or y >= img.shape[0] - 1:
            continue
        for j in range(-radius, radius + 1):
            x = c + j
            if x <= 0 or x >= img.shape[1] - 1:
                continue
            dx = (img[y, x + 1] - img[y, x - 1])
            dy = (img[y - 1, x] - img[y + 1, x])
            X.append(dx)
            Y.append(dy)
            W.append((i * i + j * j) * expf_scale)
            k += 1
    length = k
    W = np.exp(np.array(W))
    Y = np.array(Y)
    X = np.array(X)
    Ori = np.arctan2(Y, X) * 180 / np.pi
    Mag = (X ** 2 + Y ** 2) ** 0.5
    # 计算直方图的每个bin
    for k in range(length):
        bin = int(np.round((BinNum / 360.0) * Ori[k]))
        if bin >= BinNum:
            bin -= BinNum
        if bin < 0:
            bin += BinNum
        temphist[bin] += W[k] * Mag[k]
    # smooth the histogram
    # 高斯平滑
    temp = [temphist[BinNum - 1], temphist[BinNum - 2], temphist[0], temphist[1]]
    temphist.insert(0, temp[0])
    temphist.insert(0, temp[1])
    temphist.insert(len(temphist), temp[2])
    temphist.insert(len(temphist), temp[3])  # padding
    hist = []
    for i in range(BinNum):
        hist.append(
            (temphist[i] + temphist[i + 4]) * (1.0 / 16.0) + (temphist[i + 1] + temphist[i + 3]) * (4.0 / 16.0) +
            temphist[i + 2] * (6.0 / 16.0))
    # 得到主方向
    maxval = max(hist)
    return maxval, hist

def LocateKeyPoint(DoG, sigma, GuassianPyramid, n):
    #首先确定一些超参数(其中的数值参考的是论文中SIFT作者所给出的)
    BinNum=36 #直方图中将0~360度的方向范围分为36个柱
    T=0.04
    gama=10.0 #去除边缘效应的一个建议值
    sigma_init= 1.52
    SIFT_ORI_RADIUS = 3 * sigma_init #计算主方向的邻域半径。
    SIFT_ORI_PEAK_RATIO = 0.8 #计算关键点主方向时选择梯度直方图中的主要峰值
    SIFT_FIXPT_SCALE = 1 #缩放因子
    KeyPoints = []
    Octave = len(DoG)
    S = len(DoG[0])
    for o in range(Octave):
        for s in range(1, S - 1):
            # 第一步：设定阈值
            threshold = 0.5 * T / (n * 255 * SIFT_FIXPT_SCALE)  # 用于阈值化，去噪
            img_prev = DoG[o][s - 1]
            img = DoG[o][s]
            img_next = DoG[o][s + 1]
            for i in range(img.shape[0]):
                if i == 280:
                    pass
                for j in range(img.shape[1]):
                    val = img[i, j]
                    prev_9 = img_prev[max(0, i - 1):min(i + 2, img_prev.shape[0]),
                                            max(0, j - 1):min(j + 2, img_prev.shape[1])]
                    near_8 = img[max(0, i - 1):min(i + 2, img.shape[0]),
                                       max(0, j - 1):min(j + 2, img.shape[1])]
                    next_9 = img_next[max(0, i - 1):min(i + 2, img_next.shape[0]),
                                            max(0, j - 1):min(j + 2, img_next.shape[1])]
                    # 第二步：阈值化，在高斯差分金字塔中找极值
                    if np.abs(val) > threshold and (np.abs(val) >= np.abs(prev_9)).all() \
                            and (np.abs(val) >= np.abs(near_8)).all()\
                            and (np.abs(val) >= np.abs(next_9)).all(): # 如果某点大于阈值，并且 比周围8个点、上下2*9个点共26个点都大或都小，则认为是关键点
                        # 第三步：精调位置 adjustLocalExtrem：实现
                        point, x, y, layer = adjustLocalExtrem(DoG, o, s, i, j, T, gama,
                                                                sigma, n, SIFT_FIXPT_SCALE)
                        if point == None:
                            continue
                        scl_octv = point[-1] * 0.5 / (1 << o)
                        # GetMainDirection：（确定极值点的位置以后就）求主方向
                        omax, hist = GetMainDirection(GuassianPyramid[o][layer], x, y,
                                                      int(np.round(SIFT_ORI_RADIUS * scl_octv)),
                                                      sigma_init * scl_octv, BinNum)
                        mag_thr = omax * SIFT_ORI_PEAK_RATIO
                        for k in range(BinNum):
                            if k > 0:
                                l = k - 1
                            else:
                                l = BinNum - 1
                            if k < BinNum - 1:
                                r2 = k + 1
                            else:
                                r2 = 0
                            if hist[k] > hist[l] and hist[k] > hist[r2] and hist[k] >= mag_thr:
                                bin = k + 0.5 * (hist[l] - hist[r2]) / (hist[l] - 2 * hist[k] + hist[r2])
                                if bin < 0:
                                    bin = BinNum + bin
                                else:
                                    if bin >= BinNum:
                                        bin = bin - BinNum
                                temp = point[:]
                                temp.append((360.0 / BinNum) * bin)
                                KeyPoints.append(temp)
    return KeyPoints

def calcSIFTDescriptor(img, ptf, ori, scl, d, n, SIFT_DESCR_SCL_FCTR=3.0, SIFT_DESCR_MAG_THR=0.2,
                           SIFT_INT_DESCR_FCTR=512.0, FLT_EPSILON=1.19209290E-07):
        # 定义了一个函数calcSIFTDescriptor，接受图像img、坐标ptf、方向ori、尺度scl、直方图宽度d、直方图bin数n等参数
        dst = []  # 创建空列表dst用于存储描述子
        pt = [int(np.round(ptf[0])), int(np.round(ptf[1]))]  # 将坐标点取整，得到pt
        # 旋转到主方向
        cos_t = np.cos(ori * (np.pi / 180))  # 计算方向余弦值
        sin_t = np.sin(ori * (np.pi / 180))  # 计算方向正弦值
        bins_per_rad = n / 360.0  # 计算每弧度的bin数
        exp_scale = -1.0 / (d * d * 0.5)  # 指数尺度
        hist_width = SIFT_DESCR_SCL_FCTR * scl  # 计算直方图宽度
        radius = int(np.round(hist_width * 1.4142135623730951 * (d + 1) * 0.5))  # 计算半径
        cos_t /= hist_width  # 除以直方图宽度
        sin_t /= hist_width  # 除以直方图宽度
        rows = img.shape[0]
        cols = img.shape[1]
        hist = [0.0] * ((d + 2) * (d + 2) * (n + 2))  # 初始化直方图
        X = []
        Y = []
        RBin = []  #RBin用于存储rbin值
        CBin = []  #CBin用于存储cbin值
        W = []  #W用于存储权重
        k = 0  # 初始化计数器k为0
        # 外层循环遍历以radius为半径的区域
        for i in range(-radius, radius + 1):
            for j in range(-radius, radius + 1):
                # 对每个坐标进行旋转和平移
                c_rot = j * cos_t - i * sin_t
                r_rot = j * sin_t + i * cos_t
                rbin = r_rot + d // 2 - 0.5
                cbin = c_rot + d // 2 - 0.5
                r = pt[1] + i
                c = pt[0] + j
                # 如果rbin和cbin在合理范围内，并且r和c在图像边界内
                if rbin > -1 and rbin < d and cbin > -1 and cbin < d and r > 0 and r < rows - 1 and c > 0 and c < cols - 1:
                    dx = (img[r, c + 1] - img[r, c - 1])  # 计算X方向梯度
                    dy = (img[r - 1, c] - img[r + 1, c])  # 计算Y方向梯度
                    X.append(dx)  # 将X方向梯度添加到X列表中
                    Y.append(dy)  # 将Y方向梯度添加到Y列表中
                    RBin.append(rbin)  # 将rbin添加到RBin列表中
                    CBin.append(cbin)  # 将cbin添加到CBin列表中
                    W.append((c_rot * c_rot + r_rot * r_rot) * exp_scale)  # 将加权值添加到W列表中
                    k += 1  # 计数器k加1
        length = k  # 将计数器k赋值给length
        Y = np.array(Y)
        X = np.array(X)
        Ori = np.arctan2(Y, X) * 180 / np.pi  # 计算梯度方向
        Mag = (X ** 2 + Y ** 2) ** 0.5  # 计算梯度幅值
        W = np.exp(np.array(W))  # 计算加权值
        # 遍历每一个元素
        for k in range(length):
            rbin = RBin[k]  # 获取rbin值
            cbin = CBin[k]  # 获取cbin值
            obin = (Ori[k] - ori) * bins_per_rad  # 计算梯度方向偏移
            mag = Mag[k] * W[k]  # 计算梯度幅值乘以权重
            r0 = int(rbin)  # 对rbin进行取整
            c0 = int(cbin)  # 对cbin进行取整
            o0 = int(obin)  # 对obin进行取整
            rbin -= r0  # 对rbin进行调整
            cbin -= c0  # 对cbin进行调整
            obin -= o0  # 对obin进行调整
            if o0 < 0:  # 如果o0小于0
                o0 += n  # 将o0加上n
            if o0 >= n:  # 如果o0大于等于n
                o0 -= n  # 将o0减去n
            # 使用三线性插值更新直方图
            v_r1 = mag * rbin
            v_r0 = mag - v_r1
            v_rc11 = v_r1 * cbin
            v_rc10 = v_r1 - v_rc11
            v_rc01 = v_r0 * cbin
            v_rc00 = v_r0 - v_rc01
            v_rco111 = v_rc11 * obin
            v_rco110 = v_rc11 - v_rco111
            v_rco101 = v_rc10 * obin
            v_rco100 = v_rc10 - v_rco101
            v_rco011 = v_rc01 * obin
            v_rco010 = v_rc01 - v_rco011
            v_rco001 = v_rc00 * obin
            v_rco000 = v_rc00 - v_rco001

            idx = ((r0 + 1) * (d + 2) + c0 + 1) * (n + 2) + o0
            hist[idx] += v_rco000
            hist[idx + 1] += v_rco001
            hist[idx + (n + 2)] += v_rco010
            hist[idx + (n + 3)] += v_rco011
            hist[idx + (d + 2) * (n + 2)] += v_rco100
            hist[idx + (d + 2) * (n + 2) + 1] += v_rco101
            hist[idx + (d + 3) * (n + 2)] += v_rco110
            hist[idx + (d + 3) * (n + 2) + 1] += v_rco111
        # 完成直方图的最终计算
        for i in range(d):
            for j in range(d):
                idx = ((i + 1) * (d + 2) + (j + 1)) * (n + 2)
                hist[idx] += hist[idx + n]
                hist[idx + 1] += hist[idx + n + 1]
                for k in range(n):
                    dst.append(hist[idx + k])
        nrm2 = 0  # 初始化nrm2为0
        length = d * d * n  # 计算length的值
        for k in range(length):
            nrm2 += dst[k] * dst[k]  # 累加平方和
        thr = np.sqrt(nrm2) * SIFT_DESCR_MAG_THR  # 计算阈值thr
        nrm2 = 0  # 重置nrm2为0
        for i in range(length):
            val = min(dst[i], thr)  # 取dst[i]和thr的最小值
            dst[i] = val  # 更新dst[i]的值
            nrm2 += val * val  # 累加平方和
        nrm2 = SIFT_INT_DESCR_FCTR / max(np.sqrt(nrm2), FLT_EPSILON)  # 计算归一化因子
        for k in range(length):
            dst[k] = min(max(dst[k] * nrm2, 0), 255)  # 对dst[k]进行归一化
        return dst  # 返回描述子dst

def calcDescriptors(gpyr, keypoints, SIFT_DESCR_WIDTH=4, SIFT_DESCR_HIST_BINS=8):
    d = SIFT_DESCR_WIDTH
    n = SIFT_DESCR_HIST_BINS
    descriptors = []
    # keypoints(x,y,低8位组数次8位层数，尺度，主方向）
    for i in range(len(keypoints)):
        kpt = keypoints[i]
        o = kpt[2] & 255  # 组序号
        s = (kpt[2] >> 8) & 255  # 该特征点所在的层序号
        scale = 1.0 / (1 << o)  # 缩放倍数
        size = kpt[3] * scale  # 该特征点所在组的图像尺寸
        ptf = [kpt[1] * scale, kpt[0] * scale]  # 该特征点在金字塔组中的坐标
        img = gpyr[o][s]  # 该点所在的金字塔图像
        descriptors.append(calcSIFTDescriptor(img, ptf, kpt[-1], size * 0.5, d, n))  # calcSIFTDescriptor：更小的计算描述符函数
    return descriptors

def SIFT(img):
    # 构建高斯差分金字塔
    sigma = 1.6 #查阅SIFT论文知一般初始取值为1.6
    camera_sigma = 0.5
    sigma0 = np.sqrt(sigma ** 2 - camera_sigma ** 2)  # 初始sigma0
    n = 1 #超参数 表示想提取多少张图片中的特征，当然越多计算量越大
    DoG, GuassianPyramid, octaves = DoGP(img, sigma0, n)
    #测试高斯金字塔与高斯差分金字塔的建立效果
    plt.figure(1)
    for i in range(octaves):
        for j in range(n + 3):
            array = np.array(GuassianPyramid[i][j], dtype=np.float32)
            plt.subplot(octaves, n + 3, j + (i) * 4 + 1)
            plt.imshow(array.astype(np.uint8), cmap='gray')
            plt.axis('off')
    plt.show()
    plt.figure(2)
    for i in range(octaves):
        for j in range(n + 2):
            array = np.array(DoG[i][j], dtype=np.float32)
            plt.subplot(octaves, n + 3, j + (i) * 4 + 1)
            plt.imshow(array.astype(np.uint8), cmap='gray')
            plt.axis('off')
    plt.show()
    # 确定关键点
    KeyPoints = LocateKeyPoint(DoG, sigma, GuassianPyramid, n)
    #构建关键点描述子
    discriptors = calcDescriptors(GuassianPyramid, KeyPoints)  # calcDescriptors：计算描述符
    return KeyPoints,discriptors

def Lines(img, info, color=(255, 0, 0), err=700):
    result = img
    k = 0
    for i in range(result.shape[0]):
        for j in range(result.shape[1]):
            temp = (info[:, 1] - info[:, 0])
            A = (j - info[:, 0]) * (info[:, 3] - info[:, 2])
            B = (i - info[:, 2]) * (info[:, 1] - info[:, 0])
            temp[temp == 0] = 1e-9
            t = (j - info[:, 0]) / temp
            e = np.abs(A - B)
            temp = e < err
            if (temp * (t >= 0) * (t <= 1)).any():
                result[i, j] = color
                k += 1
    return result

def drawLines(X1, X2, Y1, Y2, dis, img, num=10):
    info = list(np.dstack((X1, X2, Y1, Y2, dis))[0])
    info = sorted(info, key=lambda x: x[-1])
    info = np.array(info)
    info = info[:min(num, info.shape[0]), :]
    img = Lines(img, info)
    cv2.imshow('',img.astype(np.uint8))
    for i in range(len(info)):
        start_point = (int(info[i, 0]), int(info[i, 2]))
        end_point = (int(info[i, 1]), int(info[i, 3]))
        img = cv2.line(img, start_point, end_point, 1)

def RANSAC(points1,points2,img1,img2,sigma=0.25,P=0.95):# 希望的得到正确模型的概率P
    # 1.假定模型（线性）
    k=0 #拟合直线斜率
    b=0 #拟合直线截距
    n_total = 0 #内点的数量
    iters=1000 #迭代次数
    point_list = np.vstack((points1, points2))
    for i in range(iters):
        sample_index = random.sample(range(len(point_list)), 2)
        x_1 = point_list[sample_index[0]][0]
        y_1 = point_list[sample_index[0]][1]
        x_2 = point_list[sample_index[1]][0]
        y_2 = point_list[sample_index[1]][1]
        if x_2 == x_1:
            continue
    a = (y_2 - y_1) / (x_2 - x_1)
    b0 = y_1 - a * x_1
    # 算出内点数目
    total_inlier = 0
    for index in range(len(point_list)):
        y_estimate = a * point_list[index][0] + b
        if abs(y_estimate - point_list[index][1]) < sigma:
            total_inlier += 1
        # 判断当前的模型是否比之前估算的模型好
        if total_inlier > n_total:
            iters = math.log(1 - P) / math.log(1 - pow(total_inlier / len(point_list), 2))
            n_total = total_inlier
            k = a
            b = b0
        # 判断是否当前模型已经符合超过一半的点
        if total_inlier > len(point_list) // 2:
            break
    H, modle = cv2.findHomography(points1, points2, cv2.RANSAC, 5.0)
    wrap = cv2.warpPerspective(img2, H, (img.shape[1] + img2.shape[1], img2.shape[0] + img2.shape[0]))
    wrap[0:img2.shape[0], 0:img2.shape[1]] = img1
    return k,b,wrap

def get_affine_matrix(pts1, pts2):
    # 创建并解方程组
    A = np.array([
        [pts1[0][0], pts1[0][1], 1, 0, 0, 0],
        [0, 0, 0, pts1[0][0], pts1[0][1], 1],
        [pts1[1][0], pts1[1][1], 1, 0, 0, 0],
        [0, 0, 0, pts1[1][0], pts1[1][1], 1],
        [pts1[2][0], pts1[2][1], 1, 0, 0, 0],
        [0, 0, 0, pts1[2][0], pts1[2][1], 1]
    ])
    B = np.array(pts2).flatten()
    affine_params = np.linalg.solve(A, B)
    # 转换成仿射矩阵
    affine_matrix = np.array([[affine_params[0], affine_params[1], affine_params[2]],
                              [affine_params[3], affine_params[4], affine_params[5]],
                              [0, 0, 1]])
    return affine_matrix

def transform_concatenation(img1,img2,img):
    rows, cols = img.shape[:2]
    left = 0
    right = cols
    M = get_affine_matrix()
    warpImg = cv2.warpPerspective(img2, np.linalg.inv(M), (img.shape[1], img.shape[0]))
    for col in range(0, cols):
        if img[:, col].any() and warpImg[:, col].any():  # 开始重叠的最左端
            left = col
        break
    for col in range(cols - 1, 0, -1):
        if img[:, col].any() and warpImg[:, col].any():  # 重叠的最右一列
            right = col
        break
    res = np.zeros([rows, cols, 3], np.uint8)
    for row in range(0, rows):
        for col in range(0, cols):
            if not img[row, col].any():
                res[row, col] = warpImg[row, col]
            elif not warpImg[row, col].any():
                res[row, col] = img[row, col]
            else:
                srcImgLen = float(abs(col - left))
                testImgLen = float(abs(col - right))
                alpha = srcImgLen / (srcImgLen + testImgLen)
                res[row, col] = np.clip(img[row, col] * (1 - alpha) + warpImg[row, col] * alpha, 0, 255)
    direct = warpImg.copy()
    direct[0:img1.shape[0], 0:img1.shape[1]] = img1
    warpImg[0:img.shape[0], 0:img.shape[1]] = res
    img3 = cv2.cvtColor(direct, cv2.COLOR_BGR2RGB)
    plt.imshow(img3, ), plt.show()
    img4 = cv2.cvtColor(warpImg, cv2.COLOR_BGR2RGB)
    cv2.imshow("pictures", img4)
    cv2.waitKey()
    cv2.destroyAllWindows()
    return res


if __name__ == '__main__':
    origimg = cv2.imread('XD1.png')  # 读第一张图片
    origimg = cv2.resize(origimg,(281,374))
    img = cv2.cvtColor(origimg, cv2.COLOR_BGR2GRAY)
    keyPoints, discriptors = SIFT(img)  # 用SIFT算法计算关键点（x坐标，y坐标，sigma，主方向，梯度幅值）和描述符（128维的向量）
    origimg2 = cv2.imread('XD2.png')  # 读第二张图片
    origimg2 = cv2.resize(origimg2,(281, 374))
    img2 = cv2.cvtColor(origimg2, cv2.COLOR_BGR2GRAY)
    keyPoints2, discriptors2 = SIFT(img2)  # 用SIFT算关键点和描述符

    indexs = []
    deltas = []
    for i in range(len(keyPoints2)):
        ds = discriptors2[i]
        mindetal = 10000000
        index = -1
        detal = 0
        for j in range(len(keyPoints)):
            ds0 = discriptors[j]
            d = np.array(ds)-np.array(ds0)
            detal = d.dot(d)
            if( detal <= mindetal):
                mindetal = detal
                index = j
        indexs.append(index)
        deltas.append(mindetal)
    keyPoints = np.array(keyPoints)[:,:2]
    keyPoints2 = np.array(keyPoints2)[:,:2]

    keyPoints2[:, 1] = img.shape[1] + keyPoints2[:, 1]

    origimg2 = np.array(Image.fromarray(origimg2).resize((img2.shape[1],img2.shape[0]), Image.BICUBIC))
    result = np.hstack((origimg,origimg2))

    keyPoints = keyPoints[indexs[:]]

    X1 = keyPoints[:, 1]
    X2 = keyPoints2[:, 1]
    Y1 = keyPoints[:, 0]
    Y2 = keyPoints2[:, 0]

    drawLines(X1,X2,Y1,Y2,deltas,result)#把匹配的结果放到这里画线
    cv2.waitKey(0)
    cv2.destroyAllWindows()