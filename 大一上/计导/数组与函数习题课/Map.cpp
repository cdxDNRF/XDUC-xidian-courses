#include<stdio.h>
#include<string.h>

int map(char a[],int n)
{
	char b[100]={0};
	int index=0;
	
	for(int i=0;i<n;i++)
	{
		if(a[i]=='('||a[i]=='['||a[i]=='{') //入栈
		{
			b[index] = a[i];
			index++; 			
		}
		else if(a[i]==')')  //出栈 
		{
			if(b[index-1]=='(') 
			{
				b[index-1] = 0;
				index--;				
			}
			else
				return 0;			
		}
		else if(a[i]==']')  //出栈 
		{
			if(b[index-1]=='[') 
			{
				b[index-1] = 0;
				index--;				
			}
			else
				return 0;			
		}
		else if(a[i]=='}')  //出栈 
		{
			if(b[index-1]=='{') 
			{
				b[index-1] = 0;
				index--;				
			}
			else
				return 0;			
		}

	}
	if(strlen(b)==0) 
		return 1;
	else
		return 0;
	
}


int main()
{
	char c[10][100]={0};
	int numL=0,i; 
	
	while(1)
	{
		gets(c[numL]);
		
		if(!strlen(c[numL]))
			break;
			
		numL++;
	}
	
	for(i=0;i<numL;i++)
	{
		if(map(c[i],strlen(c[i])))
			printf("Yes!\n");
		else
			printf("No!\n");
	}
	
	return 0;
	
	
}
