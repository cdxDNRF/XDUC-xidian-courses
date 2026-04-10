#include<stdio.h>
int main(){
	int n,a[1000];
	scanf("%d",&n);
	for(int i=0;i<n;i++){
		scanf("%d",&a[i]);
	}
	int sum=0,max=0,maxw,min=100000,minw;
	for(int i=0;i<n;i++){
		sum+=a[i];
		if(a[i]>max){
			max=a[i];
			maxw=i;
		}
		if(a[i]<min){
			min=a[i];
			minw=i;
		}
	}
	printf("%d %d %d %d %d",sum,max,maxw+1,min,minw+1);
	return 0;
} 
