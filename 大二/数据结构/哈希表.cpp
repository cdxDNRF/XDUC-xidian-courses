#include <stdio.h>
#define MAX_SIZE 1000

int main() {
    int m, p, key;
    int hashTable[MAX_SIZE];
    int count = 0; // 记录哈希表中关键字的个数

    // 初始化哈希表
    for (int i = 0; i < MAX_SIZE; i++) {
        hashTable[i] = -1;
    }

    // 输入哈希表长度m和除数p
    scanf("%d %d", &m, &p);

    while (1) {
        scanf("%d", &key);
        if (key == -1) {
            break;
        }

        // 检查是否已满
        if (count == m) {
            printf("Table full\n");
            break;
        }

        // 计算初始哈希位置
        int pos = key % p;
        int originalPos = pos;
        int step = 0;

        // 线性探测查找
        while (hashTable[pos] != -1 && hashTable[pos] != key) {
            pos = (pos + 1) % m;
            step++;
            if (pos == originalPos) { // 防止无限循环
                break;
            }
        }

        if (hashTable[pos] == key) {
            // 关键字已存在
            printf("%d\n", pos);
        } else {
            // 插入新的关键字
            hashTable[pos] = key;
            count++;
            printf("%d\n", pos);
        }
    }

    return 0;
}

