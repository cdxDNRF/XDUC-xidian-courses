//写一个程序将数组x中的整数以相反顺序复制到数组y中（也就是y[0]中保存x[n-1], … ,y[n-1]中保存x[0]） 

#include<stdio.h>

int main()
{
	int n, i, x[100], y[100];
	
	scanf("%d",&n);
	
	for(i=0;i<n;i++)
	{
		scanf("%d",&x[i]);
		y[n-1-i] = x[i];
	}
		
	for(i=0;i<n;i++)
	{
		printf("%d ",y[i]);
	}
		
	return 0;
}

