#include <stdio.h>

int main() {
    int n;
    scanf("%d", &n);

    int sequence[n];
    for (int i = 0; i < n; i++) {
        scanf("%d", &sequence[i]);
    }

    int maxSequenceLength = 1;
    int currentSequenceLength = 1;
    for (int i = 1; i < n; i++) {
        if (sequence[i] == sequence[i - 1]) {
            currentSequenceLength++;
            if (currentSequenceLength > maxSequenceLength) {
                maxSequenceLength = currentSequenceLength;
            }
        } else {
            currentSequenceLength = 1;
        }
    }

    printf("%d\n", maxSequenceLength);

    return 0;
}

