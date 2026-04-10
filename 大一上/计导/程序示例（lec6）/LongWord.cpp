//编程在一个已知的字符串中查找最长单词，假定字符串中只含字母和空格，空格用来分隔不同单词。

#include<stdio.h>
#include<string.h>

int main()
{
	char str[100], word[100]={0};
	int maxlen=0, i=0, j, len; //i存储字符串下标 
	
	gets(str);
	
	while(str[i])
	{
		if(str[i]!=' ') // 当前字符不是空格 
		{
			i++;
			len = 1;
			while(str[i]!=' '&&str[i]) //直到遇到下一个空格，或者字符串结束 
			{
				len++;
				i++;                  //循环结束时str[i]为空格，或者0 
			}
			if(len>maxlen)
			{
				maxlen = len; // 当前长度记录为最长单词长度 
				for(j=0;j<len;j++) //最长单词复制到word里面 
				{
					word[j] =  str[i-len+j];
					
				}
			}
		}	
			
		i++; //如果当前字符不是空格, if运行至此的str[i]为空格，或者0，查看下一个；如果当前字符是空格，if未运行，查看下一个。 
	}
	
	puts(word);
	
	return 0;
}
