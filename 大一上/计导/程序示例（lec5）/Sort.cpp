 //编写一个程序，输入两个包含5个元素的数组，先将两个数组升序排列，然后将这两个数组合并成一个升序数组
#include<stdio.h>

void sort(int x[],int num);

void inputArray(int x[],int num);

void outputArray(int x[],int num);

int main()
{
	int a[5], b[5], c[10], i;
	
	//输入数组元素 
	inputArray(a,5);
	inputArray(b,5);
	
	//合并数组 
	for(i=0;i<10;i++)
	{
		if(i<5)
			c[i] = a[i];
		else
			c[i] = b[i-5]; 			 
	}
	
	//升序排列数组
	sort(a,5); 
	sort(b,5); 
	sort(c,10); 
	
	//输出数组
	outputArray(a,5); 
	outputArray(b,5); 
	outputArray(c,10); 
	 
	return 0;
}

void sort(int x[],int num)
{
	int i,j,minIndex,temp;
	
	for(i=0;i<num-1;i++)
	{
		for(j=i+1;j<num;j++)
		{
			if(x[i]>x[j])
			{
				temp = x[i];
				x[i] = x[j];
				x[j] = temp;
			}
			
		}

	}
}

void inputArray(int x[],int num)
{
	for(int i=0;i<num;i++)
		scanf("%d",&x[i]);
}

void outputArray(int x[],int num)
{
	for(int i=0;i<num;i++)
		printf("%d ",x[i]);
	printf("\n");
}
