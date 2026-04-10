#include <stdio.h>
int isInArray(int key,int *data,int num)
{
	int i;
	for(i=0;i<num;i++)
	{
		if(key==*(data+i))
			return 1;
	}
	return 0;
}

int DeleteRepeatedInts(int *oldarrag, int *newarrag, int num)
{
	int i,count=0;
	*newarrag = *oldarrag;
	count ++;
	for(i=1;i<num;i++)
	{
		if(!isInArray(*(oldarrag+i),newarrag,count))
		{
			*(newarrag+count) = *(oldarrag+i);
			count ++;
		}
	}
	return count;
}

int main()
{
	int a[10],b[10],i,count;
	for(i=0;i<10;i++)
		scanf("%d",&a[i]);

	count = DeleteRepeatedInts(a,b,10);
	for(i=0;i<count;i++)
		printf("%d ",b[i]);
	printf("\n");
	return 0;
}
