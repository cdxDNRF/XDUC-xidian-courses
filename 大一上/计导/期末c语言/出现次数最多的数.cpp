#include<stdio.h>
int main(){
	int n,s[1000]={0};
	int num;
	int max=0,maxnum=0;
	scanf("%d",&n);
	for(int i=0;i<n;i++){
		scanf("%d",&num);
		s[num]++;
		if(s[num]>maxnum){
			maxnum=s[num];
			max=num;
		}
		else if((s[num]==maxnum)&&(num<max)){
			max=num;
		}
	} 
	printf("%d",max); 
	
	return 0;
} 
/*#include <stdio.h>

int main() {
    int n;
    scanf("%d", &n);
    int count[10001] = {0};
    int maxCount = 0;
    int minNumber = 10001;
    for (int i = 0; i < n; i++) {
        int num;
        scanf("%d", &num);
        count[num]++;
        if (count[num] > maxCount) {
            maxCount = count[num];
            minNumber = num;
        } else if (count[num] == maxCount && num < minNumber) {
            minNumber = num;
        }
    }
    printf("%d", minNumber);
    return 0;
}
*/
