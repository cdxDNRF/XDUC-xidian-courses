#include <stdio.h>
#include <stdlib.h>

// 定义多项式项的结构体
typedef struct PolyNode {
    int coef;          // 系数
    int exp;           // 指数
    struct PolyNode* next; // 指向下一项的指针
} PolyNode;

// 创建多项式节点
PolyNode* createNode(int coef, int exp) {
    PolyNode* node = (PolyNode*)malloc(sizeof(PolyNode));
    node->coef = coef;
    node->exp = exp;
    node->next = NULL;
    return node;
}

// 插入多项式项到链表
void insert(PolyNode** head, int coef, int exp) {
    if (coef == 0) return;  // 系数为0不插入
    PolyNode* newNode = createNode(coef, exp);
    if (*head == NULL || (*head)->exp > exp) {
        newNode->next = *head;
        *head = newNode;
    } else {
        PolyNode* temp = *head;
        while (temp->next && temp->next->exp < exp) {
            temp = temp->next;
        }
        newNode->next = temp->next;
        temp->next = newNode;
    }
}

// 合并两个多项式（加法或减法）
PolyNode* mergePolynomials(PolyNode* p1, PolyNode* p2, int operation) {
    PolyNode* result = NULL;
    PolyNode* t1 = p1;
    PolyNode* t2 = p2;

    while (t1 || t2) {
        if (t1 && (!t2 || t1->exp < t2->exp)) {
            // 插入t1项
            insert(&result, t1->coef, t1->exp);
            t1 = t1->next;
        } else if (t2 && (!t1 || t1->exp > t2->exp)) {
            // 插入t2项，根据operation确定是加法还是减法
            insert(&result, (operation == 0 ? 1 : -1) * t2->coef, t2->exp);
            t2 = t2->next;
        } else {
            // 指数相同，进行加减操作
            int sum = t1->coef + (operation == 0 ? 1 : -1) * t2->coef;
            if (sum != 0) {  // 如果系数为0则不插入
                insert(&result, sum, t1->exp);
            }
            t1 = t1->next;
            t2 = t2->next;
        }
    }
    return result;
}

// 打印多项式
void printPolynomial(PolyNode* head) {
    PolyNode* temp = head;
    int first = 1; // 标志是否是第一个非零项

    while (temp) {
        if (temp->coef != 0) {
            if (!first) {
                if (temp->coef > 0) {
                    printf("+");
                }
            }

            if (temp->exp == 0) {
                printf("%d", temp->coef);
            } else if (temp->exp == 1) {
                if (temp->coef == 1) {
                    printf("x");
                } else if (temp->coef == -1) {
                    printf("-x");
                } else {
                    printf("%dx", temp->coef);
                }
            } else {
                if (temp->coef == 1) {
                    printf("x^%d", temp->exp);
                } else if (temp->coef == -1) {
                    printf("-x^%d", temp->exp);
                } else {
                    printf("%dx^%d", temp->coef, temp->exp);
                }
            }
            first = 0;
        }
        temp = temp->next;
    }
    if (first) { // 如果多项式所有系数都为0
        printf("0");
    }
    printf("\n");
}

// 释放多项式链表内存
void freePolynomial(PolyNode* head) {
    while (head) {
        PolyNode* temp = head;
        head = head->next;
        free(temp);
    }
}

int main() {
    int n, m, t;
    while (scanf("%d %d %d", &n, &m, &t) == 3) {
        PolyNode* poly1 = NULL;
        PolyNode* poly2 = NULL;
        int coef, exp;

        // 读取第一个多项式
        for (int i = 0; i < n; ++i) {
            scanf("%d %d", &coef, &exp);
            insert(&poly1, coef, exp);
        }

        // 读取第二个多项式
        for (int i = 0; i < m; ++i) {
            scanf("%d %d", &coef, &exp);
            insert(&poly2, coef, exp);
        }

        // 合并两个多项式
        PolyNode* result = mergePolynomials(poly1, poly2, t);

        // 输出结果多项式
        printPolynomial(result);

        // 释放内存
        freePolynomial(poly1);
        freePolynomial(poly2);
        freePolynomial(result);
    }
    return 0;
}

