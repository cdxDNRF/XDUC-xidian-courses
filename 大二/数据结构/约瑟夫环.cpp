#include <stdio.h>
#include <stdlib.h>

// 定义链表节点结构
typedef struct Node {
    int id;         // 该人的编号
    int password;   // 该人的密码
    struct Node* next; // 指向下一个人的指针
} Node;

int main() {
    int n, m;
    scanf("%d %d", &n, &m);
    
    // 动态分配内存并初始化循环链表
    Node* head = NULL;
    Node* prev = NULL;
    for (int i = 1; i <= n; ++i) {
        Node* newNode = (Node*)malloc(sizeof(Node));
        newNode->id = i;
        scanf("%d", &newNode->password);
        newNode->next = NULL;
        
        if (head == NULL) {
            head = newNode;
        } else {
            prev->next = newNode;
        }
        prev = newNode;
    }
    // 形成循环链表
    prev->next = head;
    
    // 开始模拟出圈过程
    Node* current = head;
    Node* previous = prev;
    while (n > 0) {
        // 报数到 m 的人出圈
        for (int count = 1; count < m; ++count) {
            previous = current;
            current = current->next;
        }
        
        // 输出当前出圈人的编号
        printf("%d ", current->id);
        
        // 更新 m 值为当前出圈人的密码
        m = current->password;
        
        // 从链表中删除出圈的节点
        previous->next = current->next;
        Node* temp = current;
        current = current->next;
        free(temp);
        
        // 减少人数
        n--;
    }
    
    return 0;
}

