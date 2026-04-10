//书架上有n本不同的书，从中任取k本，有多少种取法？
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

int combinations(int n,int k)
{
	return fact(n)/fact(k)/fact(n-k);	
}

int main()
{
	int n,k;
	scanf("%d %d",&n,&k);
	printf("书架上有%d本不同的书，从中任取%d本，有%d种取法",n,k,combinations(n,k));
	return 0;
}
