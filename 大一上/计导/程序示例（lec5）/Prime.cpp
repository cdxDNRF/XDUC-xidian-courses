// 写一个函数判断一个数是不是素数,用函数返回值表示判断结果(非0表示是素数，0 表示不是素数)

#include<stdio.h>

int isPrime(int n)
{
	int i;
	
	for(i=2;i<n/2;i++)
	{
		if(n%i==0)
			return 0;
	}
	
	return 1;	
}

int main()
{
	int n;
	
	scanf("%d",&n);
	if(isPrime(n))
		printf("Yes!");
	else
		printf("No!");
		
	return 0;
}
