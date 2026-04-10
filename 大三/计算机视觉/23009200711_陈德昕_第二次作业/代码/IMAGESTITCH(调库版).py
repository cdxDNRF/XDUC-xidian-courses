import cv2
import numpy as np

def cv_show(img_name, image):
    cv2.imshow(img_name, image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

def SIFT(img):
    # 建立SIFT生成器
    descriptor = cv2.SIFT_create()
    # 检测SIFT特征点，并计算描述子
    (kps, features) = descriptor.detectAndCompute(img, None)
    # 将结果转换成NumPy数组
    kps = np.float32([kp.pt for kp in kps])
    # 返回特征点集，及对应的描述特征
    return (kps, features)

def MatchKeypoints(kps1, kps2, features1, features2, ratio = 0.5, Thresh = 3.0):
    # 建立暴力匹配器
    matcher = cv2.BFMatcher()
    # 使用KNN检测来自1、2图的SIFT特征匹配对，K=2
    rawMatches = matcher.knnMatch(features1, features2, 2)
    matches = []
    for m in rawMatches:
        # 当最近距离跟次近距离的比值小于ratio值时，保留此匹配对
        if len(m) == 2 and m[0].distance < m[1].distance * ratio:
        # 存储两个点在features1, features2中的索引值
            matches.append((m[0].trainIdx, m[0].queryIdx))
        # 当筛选后的匹配对大于4时，计算视角变换矩阵
    if len(matches) > 4:
        # 获取匹配对的点坐标
        pts1 = np.float32([kps1[i] for (_, i) in matches])
        pts2 = np.float32([kps2[i] for (i, _) in matches])
        # 计算视角变换矩阵
        (H, status) = cv2.findHomography(pts1, pts2, cv2.RANSAC, Thresh)
        # 返回结果
        return (matches, H, status)
    # 如果匹配对小于4时，返回None
    return None

def DrawMatches(img1, img2, kps1, kps2, matches, status):
    # 初始化可视化图片，将1、2图左右连接到一起
    (h1, w1) = img1.shape[:2]
    (h2, w2) = img2.shape[:2]
    vis = np.zeros((max(h1, h2), w1 + w2, 3), dtype="uint8")
    vis[0:h1, 0:w1] = img1
    vis[0:h2, w1:] = img2
    # 联合遍历，画出匹配对
    t=0
    for ((trainIdx, queryIdx), s) in zip(matches, status):
        # 当点对匹配成功时，画到可视化图上
        if s == 1:
            # 画出匹配对
            pt1 = (int(kps1[queryIdx][0]), int(kps1[queryIdx][1]))
            pt2 = (int(kps2[trainIdx][0]) + w1, int(kps2[trainIdx][1]))
            cv2.line(vis, pt1, pt2, (0, 255, 0), 1)
        if t>=100:# 选择一部分显示这样展示时便于看清楚匹配点
            break
        t= t+1
    cv_show("ImgWithLine", vis)
    # 返回可视化结果
    return vis

def ImageStitch(img1,img2, ratio=0.5, Thresh=3.0):
    #检测1、2图片的SIFT关键特征点，并计算特征描述子
    (kps1, features1) = SIFT(img1)
    (kps2, features2) = SIFT(img2)
    # 匹配两张图片的所有特征点，返回匹配结果
    M = MatchKeypoints(kps1, kps2, features1, features2, ratio, Thresh)
    # 如果返回结果为空，没有匹配成功的特征点，退出算法
    if M is None:
        return None
    # 否则，提取匹配结果
    # H是3x3视角变换矩阵
    (matches, H, status) = M
    # 将图片1进行视角变换，result是变换后图片
    result = cv2.warpPerspective(img1, H, (img1.shape[1] + img2.shape[1], img1.shape[0]))
    cv_show('result_img1', result)
    # 将图片2传入result图片最左端
    result[0:img2.shape[0], 0:img2.shape[1]] = img2
    rows, cols = np.where(result[:, :, 0] != 0)
    min_row, max_row = min(rows), max(rows) + 1
    min_col, max_col = min(cols), max(cols) + 1
    result= result[min_row:max_row, min_col:max_col,:]
    cv_show('result', result)
    # 返回匹配结果
    return result

if __name__ == '__main__':
    # 读取图像
    img1 = cv2.imread('XD1.png')
    img2 = cv2.imread('XD2.png')
    #测试用（为了减少运行时间）
    # img1 = cv2.resize(img1,(281,374))
    # img2 = cv2.resize(img2,(281,374))
    #图片更大但是耗时仅供展示用
    img1 = cv2.resize(img1,(562,748))
    img2 = cv2.resize(img2,(562,748))
    # 计算SIFT特征点和特征向量
    (kps1, features1) = SIFT(img1)
    (kps2, features2) = SIFT(img2)
    # 基于最近邻和随机取样一致性得到一个单应性矩阵
    (matches,H,status) = MatchKeypoints(kps1, kps2, features1, features2)
    # 绘制匹配结果
    DrawMatches(img1, img2, kps1, kps2, matches, status)
    # 拼接并展示结果
    ImageStitch(img1, img2)
