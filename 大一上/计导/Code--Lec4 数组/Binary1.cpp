#include<stdio.h>
int main()
{
	int a[32]={0},n,i;
	scanf("%d",&n);
	
	i = 0;
	while(n>0)
	{
		a[i] = n%2;
		n /= 2;
		i ++;
	}	
	
	for(i--;i>=0;i--)
		printf("%d",a[i]);
	
	return 0;
}
