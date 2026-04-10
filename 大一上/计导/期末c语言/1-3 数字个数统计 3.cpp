#include <stdio.h>

int main() {
    int A, B;
    scanf("%d %d", &A, &B);
    
    int multipleOf3Count = 0, multipleOf4Count = 0, multipleOf5Not2Count = 0;
    
    int start, end;
    if (A <= B) {
        start = A;
        end = B;
    } else {
        start = B;
        end = A;
    }
    
    for (int i = start; i <= end; i++) {
        if (i % 3 == 0) {
            multipleOf3Count++;
        }
        if (i % 4 == 0) {
            multipleOf4Count++;
        }
        if (i % 5 == 0 && i % 2 != 0) {
            multipleOf5Not2Count++;
        }
    }
    
    printf("%d %d %d\n", multipleOf3Count, multipleOf4Count, multipleOf5Not2Count);
    int remainder1 = multipleOf3Count % multipleOf4Count;
    int remainder2 = multipleOf3Count % multipleOf5Not2Count;
    int remainder3 = multipleOf4Count % multipleOf5Not2Count;
    int maxRemainder = remainder1 > remainder2 ? (remainder1 > remainder3 ? remainder1 : remainder3) : (remainder2 > remainder3 ? remainder2 : remainder3);
    printf("%d", maxRemainder);
    
    return 0;
}

