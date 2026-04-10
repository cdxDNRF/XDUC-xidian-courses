/*第一趟排序:在n个元素中，将每个元素与第一个元素比较，若比它小，则交换位置，第一趟结束，最小的元素升到第一元素位置；
第二趟排序：在n-1个元素中，将每个元素与第二个元素比较，若比它小，则交换位置；
第i趟在n-i+1个元素中，将每个元素与第i个元素比较，若比它小，则交换位置，…，一直到剩下的数只有一个为止。*/

#include<stdio.h>

int main()
{
	int data[8],i,j,minIndex,temp;
	
	for(i=0;i<8;i++)
		scanf("%d",&data[i]);	
	
	for(i=0;i<7;i++) 
	{		
		for(j=i+1;j<8;j++) 
		{
			if(data[i]>data[j])
			{
				temp = data[i];
				data[i] = data[j];
				data[j] = temp;
			}
		}
	}		

	for(i=0;i<8;i++)
	{
		printf("%d ", data[i]);
	}	

	return 0;
} 
