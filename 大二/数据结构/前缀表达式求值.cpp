#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <ctype.h>

#define MAX 100 // 栈的最大容量

// 定义栈结构
typedef struct {
    int data[MAX];
    int top;
} Stack;

// 初始化栈
void initStack(Stack *s) {
    s->top = -1;
}

// 检查栈是否为空
int isEmpty(Stack *s) {
    return s->top == -1;
}

// 检查栈是否已满
int isFull(Stack *s) {
    return s->top == MAX - 1;
}

// 压栈
void push(Stack *s, int value) {
    if (isFull(s)) {
        printf("Stack overflow\n");
        exit(1);
    }
    s->data[++s->top] = value;
}

// 弹栈
int pop(Stack *s) {
    if (isEmpty(s)) {
        printf("Stack underflow\n");
        exit(1);
    }
    return s->data[s->top--];
}

// 计算两个操作数的运算结果
int calculate(int op1, int op2, char operator) {
    switch (operator) {
        case '+': return op1 + op2;
        case '-': return op1 - op2;
        case '*': return op1 * op2;
        case '/': 
            if (op2 == 0) {
                printf("Division by zero error\n");
                exit(1);
            }
            return op1 / op2;
        default:
            printf("Invalid operator\n");
            exit(1);
    }
}

// 求前缀表达式的值
int evaluatePrefix(char *expression) {
    Stack s;
    initStack(&s);

    // 分割表达式为字符串数组
    char *tokens[MAX];
    int tokenCount = 0;

    // 按空格拆分字符串
    char *token = strtok(expression, " ");
    while (token != NULL) {
        tokens[tokenCount++] = token;
        token = strtok(NULL, " ");
    }

    // 从右到左处理前缀表达式
    for (int i = tokenCount - 1; i >= 0; i--) {
        if (isdigit(tokens[i][0])) { 
            // 如果是数字，将其转换为整数并压栈
            push(&s, atoi(tokens[i]));
        } else {
            // 如果是运算符，则连续弹出两个操作数进行运算
            int op1 = pop(&s);
            int op2 = pop(&s);
            int result = calculate(op1, op2, tokens[i][0]);
            // 将结果压回栈中
            push(&s, result);
        }
    }

    // 最后栈顶的值就是表达式的计算结果
    return pop(&s);
}

int main() {
    char expression[MAX];
    // 输入前缀表达式
    fgets(expression, MAX, stdin);

    // 去掉换行符
    expression[strcspn(expression, "\n")] = 0;

    // 计算表达式的值
    int result = evaluatePrefix(expression);

    // 输出结果
    printf("%d\n", result);

    return 0;
}

