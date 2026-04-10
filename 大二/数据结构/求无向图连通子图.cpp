#include <stdio.h>
#include <string.h>

#define MAXN 100

int graph[MAXN][MAXN]; // 邻接矩阵表示图
int visited[MAXN];     // 标记节点是否访问过
int component_size;    // 当前连通子图的顶点个数

void dfs(int node, int n) {
    visited[node] = 1;
    component_size++;
    for (int i = 1; i <= n; i++) {
        if (graph[node][i] && !visited[i]) {
            dfs(i, n);
        }
    }
}

int main() {
    int n, m;
    scanf("%d %d", &n, &m);

    // 初始化邻接矩阵和访问数组
    memset(graph, 0, sizeof(graph));
    memset(visited, 0, sizeof(visited));

    // 读取边的信息并填充邻接矩阵
    for (int i = 0; i < m; i++) {
        int u, v;
        scanf("%d %d", &u, &v);
        graph[u][v] = 1;
        graph[v][u] = 1;
    }

    int component_count = 0;      // 连通子图的数量
    int component_sizes[MAXN];   // 每个连通子图的大小

    // 遍历所有节点，找到未访问的节点并开始DFS
    for (int i = 1; i <= n; i++) {
        if (!visited[i]) {
            component_size = 0;
            dfs(i, n);
            component_sizes[component_count++] = component_size;
        }
    }

    // 输出连通子图的个数
    printf("%d\n", component_count);

    // 对连通子图的大小排序
    for (int i = 0; i < component_count - 1; i++) {
        for (int j = 0; j < component_count - i - 1; j++) {
            if (component_sizes[j] > component_sizes[j + 1]) {
                int temp = component_sizes[j];
                component_sizes[j] = component_sizes[j + 1];
                component_sizes[j + 1] = temp;
            }
        }
    }

    // 输出连通子图的大小
    for (int i = 0; i < component_count; i++) {
        if (i > 0) printf(" ");
        printf("%d", component_sizes[i]);
    }
    printf("\n");

    return 0;
}

