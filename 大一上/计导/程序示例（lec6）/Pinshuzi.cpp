#include<stdio.h>
#include<string.h>
#include<stdlib.h>

int GetInt(char *x)
{
	int i,n=0,len;
	len = strlen(x);
	for(i=0;i<len;i++)
	{
		if(*x>='0'&&*x<='9')
		{
			n = n*10 + *x - '0'; 

		}
		x++;
	}
	return n;
}

int GetFactor(int n)
{
	int i;
	
	if(n==0)
	{
		return 0;
	}		
	else
	{
		for(i=n/2;i>0;i--)
		{
			if(n%i==0)
				return i;
		}		
	}	
}


int main()
{
	char str[100] = {0};
	int number,factor,len;
	
	while(1)
	{
		// 输入字符串 
		gets(str);
		
		// 判断是否为空 
		len = strlen(str);
		if(len == 0)
			break;
		
		// 拼无符号整数
		number = GetInt(str);
		
		// 找最大因子 
		factor = GetFactor(number); 
		
		printf("%d \n",factor); 
				
	} 
	
	return 0;
		
}
