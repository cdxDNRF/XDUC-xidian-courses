//有一篇文章，共有3行文字，每行最多有80个字符。要求分别统计出其中英文大写字母、小写字母、数字的个数。 

#include<stdio.h>
#include<string.h>

int main()
{
	char str[80];
	int i,k,capL,lowL,digL,space,other;
	
	capL = lowL = digL = space = other = 0;
	
	for(k=0;k<3;k++)
	{
		gets(str);
		
		int len = strlen(str);
		
		for(i=0;i<len;i++)
		{
			if(str[i]>='A'&&str[i]<='Z')
				capL ++;
			else if(str[i]>='a'&&str[i]<='z')
				lowL ++;
			else if(str[i]>='0'&&str[i]<='9')
				digL ++;
			else if(str[i]==' ')
				space ++;
			else
				other ++;
		}
	}
	printf("%d\n%d\n%d\n%d\n%d\n",capL,lowL,digL,space,other);
	return 0;
}
