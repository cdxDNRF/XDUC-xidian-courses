#include<stdio.h> 

int huiwen(int n)
{
	int num = 0,a[100],i=0,j;
	
	while(n)
	{
		a[num] = n%10;     //取出n中的每一位数字，存于a数组中 
		n = n/10;
		num++;
	}
	
	j = num-1;
	
	while(i<j)             //判断前后数字是否相同 
	{
		if(a[i]!=a[j])
		 break;
		 
		 i++;
		 j--;		 
	}
	
	if(i>=j)
		return 1;
	else
		return 0;
	
}



int main()
{
	int n;
	scanf("%d",&n);
	
	if(huiwen(n))
		printf("Yes!");
	else
		printf("No!");

	return 0;	
}
