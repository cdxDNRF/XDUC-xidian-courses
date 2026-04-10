#define _CRT_SECURE_NO_WARNINGS
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

#define MAX_VARS 26

// 获取命题变元的位置
int getVarIndex(char var) {
    return var - 'A';
}

// 解析并计算命题公式的真值
int evaluateFormula(char* formula, int* truthValues) {
    int len = strlen(formula);
    char stack[100];
    int stackTop = -1;

    for (int i = 0; i < len; i++) {
        char c = formula[i];

        if (c >= 'A' && c <= 'Z') {
            stack[++stackTop] = truthValues[getVarIndex(c)] ? '1' : '0';
        }
        else if (c == '!') {
            char operand = stack[stackTop--];
            stack[++stackTop] = (operand == '0') ? '1' : '0';
        }
        else if (c == '+') {
            char operand2 = stack[stackTop--];
            char operand1 = stack[stackTop--];
            stack[++stackTop] = (operand1 == '1' || operand2 == '1') ? '1' : '0';
        }
        else if (c == '*') {
            char operand2 = stack[stackTop--];
            char operand1 = stack[stackTop--];
            stack[++stackTop] = (operand1 == '1' && operand2 == '1') ? '1' : '0';
        }
        else if (c == '-') {
            char operand2 = stack[stackTop--];
            char operand1 = stack[stackTop--];
            stack[++stackTop] = (operand1 == '0' || operand2 == '1') ? '1' : '0';
        }
        else if (c == '=') {
            char operand2 = stack[stackTop--];
            char operand1 = stack[stackTop--];
            stack[++stackTop] = (operand1 == operand2) ? '1' : '0';
        }
    }

    return stack[stackTop] == '1';
}

// 枚举所有可能的真值组合
int isSatisfiable(char* formula) {
    int numVars = 0;
    int usedVars[MAX_VARS] = { 0 };

    // 确定命题公式中有哪些变元
    for (int i = 0; formula[i] != '\0'; i++) {
        if (formula[i] >= 'A' && formula[i] <= 'Z') {
            usedVars[getVarIndex(formula[i])] = 1;
        }
    }

    for (int i = 0; i < MAX_VARS; i++) {
        if (usedVars[i]) {
            numVars++;
        }
    }

    int totalCombinations = (int)pow(2, numVars);
    int truthValues[MAX_VARS] = { 0 };

    // 对于每一个真值组合，计算公式的真值
    for (int i = 0; i < totalCombinations; i++) {
        int combination = i;
        for (int j = 0; j < MAX_VARS; j++) {
            if (usedVars[j]) {
                truthValues[j] = combination % 2;
                combination /= 2;
            }
        }
        if (evaluateFormula(formula, truthValues)) {
            return 1;
        }
    }

    return 0;
}

int main() {
    char formula[100];

    // 读取输入
    fgets(formula, sizeof(formula), stdin);
    formula[strcspn(formula, "\n")] = '\0';

    // 判断是否可满足
    if (isSatisfiable(formula)) {
        printf("Yes\n");
    }
    else {
        printf("No\n");
    }

    return 0;
}
