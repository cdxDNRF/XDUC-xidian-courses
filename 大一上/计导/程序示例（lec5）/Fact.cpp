//求n的阶乘的函数

#include<stdio.h>

int fact(int n)
{
	int i,result=1;
	for(i=1;i<n;i++)
	{
		result *= i;
	}
	return result;
}

int main()
{
	int n;
	scanf("%d",&n);
	printf("%d!=%d",n,fact(n));
	return 0;
}
