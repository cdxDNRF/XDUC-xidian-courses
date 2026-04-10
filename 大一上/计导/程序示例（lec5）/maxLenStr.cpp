#include<stdio.h>
#include<string.h>
int main()
{
	char line[100],max_line[100]={0};
	int maxlen=0,curlen;
	while(1)
	{
		gets(line);
		if(strcmp(line,"***end***")==0)
			break;
		curlen = strlen(line);
		if(curlen>maxlen)
		{
			strcpy(max_line,line);
			maxlen = curlen;
		}
	} 
	printf("%d:%s\n",maxlen,max_line);
	return 0;
}
