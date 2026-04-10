#include <stdio.h>

#define MAX 100

// 定义方向数组
int direction[4][2] = {
    {0, 1},  // 向右
    {1, 0},  // 向下
    {0, -1}, // 向左
    {-1, 0}  // 向上
};

// 迷宫信息
int maze[MAX][MAX]; // 迷宫矩阵
int visited[MAX][MAX]; // 访问标记
int path[MAX * MAX][3]; // 记录路径 (i, j, d)
int m, n; // 迷宫大小
int pathLen = 0; // 当前路径长度

// 检查是否可以移动到某个位置
int isValidMove(int x, int y) {
    return x >= 0 && x < m && y >= 0 && y < n && maze[x][y] == 0 && !visited[x][y];
}

// 回溯法求解迷宫路径
int solveMaze(int x, int y, int ex, int ey) {
    if (x == ex && y == ey) { // 到达终点
        return 1;
    }

    for (int d = 0; d < 4; d++) {
        int nx = x + direction[d][0];
        int ny = y + direction[d][1];

        if (isValidMove(nx, ny)) {
            visited[nx][ny] = 1; // 标记为已访问
            path[pathLen][0] = x + 1; // 记录当前点 (行号+1)
            path[pathLen][1] = y + 1; // 记录当前点 (列号+1)
            path[pathLen][2] = d + 1; // 记录方向 (d=0表示右, d=1表示下, ...)
            pathLen++;

            if (solveMaze(nx, ny, ex, ey)) {
                return 1;
            }

            // 回溯
            pathLen--;
            visited[nx][ny] = 0;
        }
    }
    return 0; // 无法找到路径
}

int main() {
    int startX, startY, endX, endY;

    // 输入迷宫大小
    scanf("%d %d", &m, &n);

    // 输入起点和终点位置
    scanf("%d %d", &startX, &startY);
    scanf("%d %d", &endX, &endY);

    // 输入迷宫矩阵
    for (int i = 0; i < m; i++) {
        for (int j = 0; j < n; j++) {
            scanf("%d", &maze[i][j]);
            visited[i][j] = 0; // 初始化访问标记
        }
    }

    // 起点位置调整为从 0 开始
    startX -= 1;
    startY -= 1;
    endX -= 1;
    endY -= 1;

    visited[startX][startY] = 1; // 标记起点为已访问

    if (solveMaze(startX, startY, endX, endY)) {
        // 输出路径
        for (int i = 0; i < pathLen; i++) {
            printf("(%d,%d,%d)", path[i][0], path[i][1], path[i][2]);
            if (i < pathLen - 1) {
                printf(",");
            }
        }
        printf("\n");
    } else {
        printf("no\n");
    }

    return 0;
}

