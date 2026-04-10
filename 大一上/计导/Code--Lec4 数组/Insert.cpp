 //有一个已排序好的升序数组a[11]={1,6,13,17,28,40,56,78,89,100}，今输入一个数，要求按原来排序的规律将它插入数组中。


#include<stdio.h>

int main()
{
	int i,j,temp,a[11]={1,6,13,17,28,40,56,78,89,100},n=10,num;
	
	scanf("%d",&num);
	
	if(num>a[9])
	{
		a[10] = num;
	}
	else
	{
		i = 0;
		
		while(a[i]<num)
			i++;
			
		for(j=9;j>=i;j--)
		{
			a[j+1] = a[j];
		}
		
		a[i] = num;
	}

		
	for(i=0;i<11;i++)
		printf("%d ",a[i]);

		
	return 0;
}
