/*起泡排序(Bubble Sorting)的基本思想是：将相邻位置的元素进行比较，若为逆序则交换之。
若在一趟排序过程中没有进行过交换记录的操作，则整个排序过程终止。*/

#include<stdio.h>

int main()
{
	int data[8],i,j,flag,temp;
	
	for(i=0;i<8;i++)
		scanf("%d",&data[i]);	
		
	for(i=0,flag=1;i<7&&flag;i++)	
	{
		flag = 0;
		for(j=0;j<7-i;j++)
		{
			if(data[j]>data[j+1])
			{
				temp = data[j];
				data[j] = data[j+1];
				data[j+1] = temp;
				flag = 1;
			}			
		}
	}
		
	for(i=0;i<8;i++)
	{
		printf("%d ", data[i]);
	}	

	return 0;
} 
