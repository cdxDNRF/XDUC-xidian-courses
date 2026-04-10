#include<stdio.h>
#include<string.h>
#include<stdlib.h>

int main()
{
	char str[100], dst[50]={0}, ds[10]={0};
	int i;
	char *p = str, *q = dst; 
	
	gets(str);
	
	while(*p)
	{
		i = 1;		
		while(*(p+i)==*p)
		{
			i++;			
		}
		
		if(i>2)
		{
			*q++ = *p;
			itoa(i,ds,10);
			strcat(q,ds);
			q = q + strlen(ds);
			p = p + i;
		}
		else 
		{
			for(int j=0;j<i;j++)
				*q++ = *p++;
		}

	}
	
	puts(dst);
		
	return 0;
}
