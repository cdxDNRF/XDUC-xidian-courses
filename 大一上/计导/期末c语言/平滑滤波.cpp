#include<stdio.h>
int main(){
	int n,a[1000];
	scanf("%d",&n);
	int i;
	for(i=0;i<n;i++)
	{
		scanf("%d",&a[i]);
	}
	int y[1000];
	y[0]=(a[0]+a[1]+a[2])/3;
	y[1]=y[0];
	for(i=2;i<n;i++)
	{
		y[i]=(a[i-1]+a[i]+a[i+1])/3;
	}
	for(i=0;i<n-1;i++){
		printf("%d ",y[i]);
	}
	printf("%d",y[n-2]);
	
	return 0;
}
/*#include <stdio.h>

int main() {
    int n;
    scanf("%d", &n);
    int x[n];
    for (int i = 0; i < n; i++) {
        scanf("%d", &x[i]);
    }
    int y=(x[0]+x[1]+x[2])/3;
    printf("%d",y);
    
    for (int i = 1; i < n-1; i++) {
        int sum = 0;
        int count = 0;
        for (int j = i - 1; j <= i + 1; j++) {
            if (j >= 0 && j < n) {
                sum += x[j];
                count++;
            }
        }
        printf("%d ", sum / count);
    }
    return 0;
}*/

