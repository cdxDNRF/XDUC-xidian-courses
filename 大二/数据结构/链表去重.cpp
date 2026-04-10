#include <stdio.h>
#include <stdlib.h>

#define MAX_NODES 100000
#define ABS(x) ((x) < 0 ? -(x) : (x))

typedef struct Node {
    int address;
    int key;
    int next;
    int valid;
} Node;

Node nodes[MAX_NODES];
int abs_visited[10001] = {0};  // 记录绝对值是否出现过

int main() {
    int start, n;
    scanf("%d %d", &start, &n);

    // 初始化所有结点的有效性为 0
    for (int i = 0; i < MAX_NODES; i++) {
        nodes[i].valid = 0;
    }

    // 读取结点信息
    for (int i = 0; i < n; i++) {
        int addr, key, next;
        scanf("%d %d %d", &addr, &key, &next);
        nodes[addr].address = addr;
        nodes[addr].key = key;
        nodes[addr].next = next;
        nodes[addr].valid = 1; // 标记为有效
    }

    // 去重逻辑
    int current = start;
    int prev = -1;
    int result_count = 0;

    while (current != -1) {
        int abs_key = ABS(nodes[current].key);
        if (abs_visited[abs_key]) {
            // 如果绝对值重复，跳过当前结点
            if (prev != -1) {
                nodes[prev].next = nodes[current].next; // 将前一个结点的 next 指向当前结点的 next
            }
        } else {
            // 绝对值第一次出现
            abs_visited[abs_key] = 1;
            prev = current; // 更新前一个结点
            result_count++;
        }
        current = nodes[current].next; // 移动到下一个结点
    }

    // 输出结果
    printf("%d\n", result_count);
    current = start;
    while (current != -1 && nodes[current].valid) {
        printf("%05d %d ", nodes[current].address, nodes[current].key);
        if (nodes[current].next != -1) {
            printf("%05d\n", nodes[current].next);
        } else {
            printf("-1\n");
        }
        current = nodes[current].next;
    }

    return 0;
}

