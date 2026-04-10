//从键盘输入一个不大于5位的整数n（如n=86714），要求用数组完成：（1）输出其逆序数，如输出41768；（2）输出其降序数，如输出87641 

#include<stdio.h>

int main()
{
	int n, i, j, number, maxindex, a[5] = {0};
	
	scanf("%d",&n);
	
	i = 0;
	
	//取每位数字 
	while(n)
	{
		a[i] = n%10;
		n = n/10;
		i++;
	}
	number = i;
	
	//输出逆序数 
	for(i=0;i<number;i++)
	{
		printf("%d",a[i]);
	}
	printf("\n");
			
	//降序排列 
	for(i=0;i<number-1;i++)
	{
		maxindex = i;
		for(j=i+1;j<number;j++)
		{
			if(a[maxindex]<a[j])
				maxindex = j;
		}
		if(maxindex!=i)
		{
			int temp;
			temp = a[maxindex];
			a[maxindex] = a[i];
			a[i] = temp;
		}
	} 
	
	//输出降序数 
	for(i=0;i<number;i++)
	{
		printf("%d",a[i]);
	}		
		
	return 0;
}
