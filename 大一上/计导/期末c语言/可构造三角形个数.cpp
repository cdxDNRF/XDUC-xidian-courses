#include<stdio.h>
int main(){
	int n;
	scanf("%d",&n);
	int i,c=0,a[1000];
	for(i=0;i<n;i++)
	{
		scanf("%d",&a[i]);
	}
	for(i=0;i<(n-2);i++){
		if((a[i]+a[i+1])>a[i+2]&&(a[i+2]+a[i+1])>a[i]&&(a[i]+a[i+2])>a[i+1]){
			c++;
		}
	}
	printf("%d",c);
	return 0;
} 
