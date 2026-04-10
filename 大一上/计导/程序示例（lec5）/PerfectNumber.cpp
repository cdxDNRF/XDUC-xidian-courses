//请写一个程序，给出指定整数范围[1，10000]内的所有完数。
//一个数如果恰好等于除它本身外的所有因子之和，这个数就称为“完数”。
//例如6是完数，因为6=1＋2＋3。判断是不是完数用一个函数完成。

#include<stdio.h>

int isPerfectNumber(int n)
{
	int i,sum=0;
	for(i=1;i<=n/2;i++)
	{
		if(n%i==0)
			sum +=i;
	}

		return sum == n;
}

int main()
{
	int i;
	for(i=1;i<=10000;i++)
	{
		if(isPerfectNumber(i))
			printf("%d ",i);
	}
	return 0;
}
