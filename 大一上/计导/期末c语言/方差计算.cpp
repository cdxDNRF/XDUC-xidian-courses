#include<stdio.h>
int main(){
	int n,i,sum,num[1000],p,x=0;
	scanf("%d",&n);
	for(i=0;i<n;i++){
		scanf("%d",&num[i]);
		x+=num[i];		
	}
	sum=x/i; 
	int k=i;
	int ss=0;
	for(i=0;i<n;i++)
	{
		ss+=(sum-num[i])*(sum-num[i]);
	}
	p=ss/i;
	printf("%d",p);
	return 0;
} 
