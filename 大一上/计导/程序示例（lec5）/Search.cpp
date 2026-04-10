//编写一个数组搜索的函数，判断需搜索的key值是否在数组x中，若在，返回1，否则返回0。 
 
#include<stdio.h>
#include<time.h>
#include<stdlib.h>

void rand_int(int x[], int num);

int search(int x[],int num, int n);

int main()
{
	int num,key;
	
	//输入待搜索的数组长度和key值 
	scanf("%d %d",&num, &key);
	 
	//产生数组 
	int a[num];
	rand_int(a,num);
	
	//输出结果	
	for(int i=0;i<num;i++)
		printf("%d ", a[i]);
	printf("\n");
			
	if(search(a,num,key))
		printf("Yes!");
	else
		printf("No!");
		 	
	return 0;	
} 

void rand_int(int x[], int num)
{
    int i;
    srand(time(0));
    for(i = 0; i<num; i++)
        x[i] = rand()%10;
}

int search(int x[],int num,int n)
{
	for(int i=0;i<num;i++)
	{
		if(x[i]==n)
			return 1;			
	}
	return 0;
}
