#include <stdio.h>
#include <ctype.h>
#include <string.h>

#define MAX 100

// 定义一个栈结构
typedef struct {
    int data[MAX];
    int top;
} Stack;

// 初始化栈
void initStack(Stack *stack) {
    stack->top = -1;
}

// 判断栈是否为空
int isEmpty(Stack *stack) {
    return stack->top == -1;
}

// 判断栈是否满
int isFull(Stack *stack) {
    return stack->top == MAX - 1;
}

// 入栈操作
void push(Stack *stack, int value) {
    if (!isFull(stack)) {
        stack->data[++stack->top] = value;
    } else {
        printf("栈溢出\n");
    }
}

// 出栈操作
int pop(Stack *stack) {
    if (!isEmpty(stack)) {
        return stack->data[stack->top--];
    } else {
        printf("栈为空\n");
        return 0; // 返回默认值
    }
}

// 计算后缀表达式
int evaluatePostfix(const char *expression) {
    Stack stack;
    initStack(&stack);
    
    for (int i = 0; i < strlen(expression); i++) {
        char ch = expression[i];
        
        if (isdigit(ch)) {
            // 如果是操作数，入栈
            push(&stack, ch - '0');
        } else {
            // 如果是操作符，弹出两个操作数进行计算
            int b = pop(&stack); // 第二个操作数
            int a = pop(&stack); // 第一个操作数
            int result;
            
            switch (ch) {
                case '+': result = a + b; break;
                case '-': result = a - b; break;
                case '*': result = a * b; break;
                case '/': 
                    if (b != 0) {
                        result = a / b;
                    } else {
                        printf("除数不能为零\n");
                        return 0;
                    }
                    break;
                default:
                    printf("无效操作符\n");
                    return 0;
            }
            // 将计算结果入栈
            push(&stack, result);
        }
    }
    
    // 栈中最后一个元素即为结果
    return pop(&stack);
}

int main() {
    char expression[MAX];
    printf("请输入后缀表达式：");
    scanf("%s", expression);
    
    int result = evaluatePostfix(expression);
    printf("表达式的值为：%d\n", result);
    
    return 0;
}

