import matplotlib.pyplot as plt
import numpy as np

data = np.random.randint(0, 100, 1000)

snum = {}
for num in data:
    if num in snum:
        snum[num] += 1
    else:
        snum[num] = 1

for num, count in snum.items():
    print(f"数字: {num}, 频数: {count}")

plt.hist(data, bins=100, edgecolor='black')
plt.xlabel('数字')
plt.ylabel('频数')
plt.title('直方图')
plt.show()