#define _CRT_SECURE_NO_WARNINGS
#include <stdio.h>

#define N 100 // 假设集合大小最大为100

int relation[N * (N + 1) / 2]; // 存储下三角关系矩阵的一维数组
int visited[N]; // 标记元素是否已被访问
int equivalenceClasses[N][N]; // 存储等价类
int classCount = 0; // 等价类计数器

void dfs(int n, int i, int classIndex) {
    visited[i] = 1;
    equivalenceClasses[classCount][classIndex] = i;
    for (int j = 0; j < n; ++j) {
        if (!visited[j] && relation[i * (i + 1) / 2 + j] == 1) {
            dfs(n, j, classIndex + 1);
        }
    }
}

void findEquivalenceClasses(int n) {
    for (int i = 0; i < n; ++i) {
        if (!visited[i]) {
            dfs(n, i, 0);
            classCount++;
        }
    }
}

int main() {
    int n;
    scanf("%d", &n);

    // 读取关系矩阵并转换为下三角存储
    for (int i = 0; i < n; ++i) {
        for (int j = i; j < n; ++j) {
            scanf("%d", &relation[i * (i + 1) / 2 + j]);
            if (i != j && relation[i * (i + 1) / 2 + j] != relation[j * (j + 1) / 2 + i]) {
                printf("关系不是对称的\n");
                return 1;
            }
        }
    }

    // 检查自反性
    for (int i = 0; i < n; ++i) {
        if (relation[i * (i + 1) / 2 + i] != 1) {
            printf("关系不是自反的\n");
            return 1;
        }
    }

    // 求解等价类
    findEquivalenceClasses(n);

    // 输出等价类
    for (int i = 0; i < classCount; ++i) {
        printf("等价类 %d: ", i + 1);
        for (int j = 0; j < n && equivalenceClasses[i][j] != 0; ++j) {
            printf("%d ", equivalenceClasses[i][j] + 1); // 假设集合元素从1开始编号
        }
        printf("\n");
    }

    return 0;
}