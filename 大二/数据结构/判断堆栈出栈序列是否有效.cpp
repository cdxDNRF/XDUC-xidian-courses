#include <stdio.h>

#define MAX 10

int isValidStackSequence(int n, int sequence[]) {
    int stack[MAX], top = -1; // 定义一个栈和栈顶指针
    int current = 1; // 输入序列从1开始
    for (int i = 0; i < n; i++) {
        int num = sequence[i];
        
        // 将当前输入序列的数压栈，直到栈顶等于需要的数字
        while (current <= n && (top == -1 || stack[top] != num)) {
            stack[++top] = current++; // 入栈
        }
        
        // 如果栈顶等于需要的数字，弹出栈顶
        if (stack[top] == num) {
            top--; // 出栈
        } else {
            // 如果栈顶不等于需要的数字，序列无效
            return 0;
        }
    }
    return 1; // 全部匹配
}

int main() {
    int n;
    printf("请输入序列长度 n：");
    scanf("%d", &n);
    
    if (n >= 10) {
        printf("序列长度过长！\n");
        return 1;
    }
    
    int sequence[MAX];
    printf("请输入需要判断的出栈序列：");
    for (int i = 0; i < n; i++) {
        scanf("%d", &sequence[i]);
    }
    
    if (isValidStackSequence(n, sequence)) {
        printf("yes\n");
    } else {
        printf("no\n");
    }
    
    return 0;
}

