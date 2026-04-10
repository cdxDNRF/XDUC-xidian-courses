//定义一个函数，对于给定一个位数不超过5位的十进制整数n，求解并返回其从右边数第k位上的数字(0<k<5)，若k大于n的位数，则返回0。

#include<stdio.h>

int  digit(int n, int k)
{
	int i=0,a;
	
	while(n>0&&i<k)
	{
		a = n%10;
		n = n/10;
		i++;
	}
	
	if(i==k)
		return a;
	else
		return 0;

}


int main()
{
	int n,k;
	
	scanf("%d %d",&n,&k);
	
	printf("%d",digit(n,k));
	
	return 0;
}
