#include <stdio.h>

int main() {
    int a1, a2, n;
    printf("Enter a1, a2 and n: ");
    scanf("%d %d %d", &a1, &a2, &n);
    int sequence[n];
    sequence[0] = a1;
    sequence[1] = a2;
    for (int i = 2; i < n; i++) {
        int product = sequence[i - 2] * sequence[i - 1];
        int count = 0;
        while (product > 0) {
            int digit = product % 10;
            product /= 10;
            sequence[i + count] = digit;
            count++;
        }
        i += count - 1;
    }
    printf("The sequence is: ");
    for (int i = 0; i < n; i++) {
        printf("%d ", sequence[i]);
    }
    return 0;
}

