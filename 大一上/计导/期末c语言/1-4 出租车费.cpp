#include <stdio.h>

int main() {
    float distance;
    int stopTime;
    scanf("%f %d", &distance, &stopTime);
    
    float totalFare = 10; // 起步费
    if (distance > 3) {
        if (distance <= 10) {
            totalFare += (distance - 3) * 2; // 起步后10公里内的费用
        } 
        else if(distance>10&&distance<=13){
        	totalFare+=7*2+(distance-10)*2*1.5;
		} 
		else if(distance>13) {
            totalFare += 10 * 2 + (distance - 10) * 2 * 1.5; // 超过10公里的费用
        }
    }
    
    int extraTime = stopTime / 5;
    totalFare += extraTime * 2; // 停车费用
    
    printf("%.1f", totalFare);
    
    return 0;
}


