//从键盘输入一个不大于5位的整数n（如n=86714），要求用数组完成：输出其逆序数，如输出41768.

#include<stdio.h>

int main()
{
	int n, i, number, a[5] = {0};
	
	scanf("%d",&n);
	
	i = 0;
	
	while(n)
	{
		a[i] = n%10;
		//printf("%d",a[i]);
		n = n/10;
		i++;
	}
	number = i;
	
	for(i=0;i<number;i++)
	{
		printf("%d",a[i]);
	}
		
	return 0;
}
