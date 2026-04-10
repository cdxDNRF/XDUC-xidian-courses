#include<stdio.h>
int cai(int k){
	int sum=0;
	
	for(;k>0;k/=10){
		sum+=k%10;
	}
	return sum;
}
int main(){
	int n,a[10000];
	scanf("%d",&n);
	int i;
	for(i=0;i<n;i++){
		scanf("%d",&a[i]);
	} 
	int sum=0;
	for(i=0;i<n;i++)
	{
		sum+=cai(a[i]); 
	}
	printf("%d",sum%10);
	return 0;
} 
