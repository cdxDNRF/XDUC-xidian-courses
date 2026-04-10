//写函数 squeeze(char s1[], char s2[])，它从字符串s1中删除串s2里包含的所有字符（而且保证剩下的字符仍然按照原来顺序连续排列，形成字符串）

#include<stdio.h>
#include<string.h>

void squeeze(char s1[], char s2[])
{
	int i, j, num=0;
	char temp[100];
	for(i=0;s1[i];i++) //扫描s1中每个字符
	{
		for(j=0;s2[j];j++) //s1中每个字符和s2中的每个字符对比，若都不相同，将此字符存入temp 
		{
			if(s1[i]==s2[j])
				break;
		}
		if(s2[j]==0)
		{
			temp[num]=s1[i];
			num++;			
		}		
	} 
	for(i=0;i<num;i++)
	{
		s1[i] = temp[i];
	}
	s1[i] = 0;	
}

int main()
{
	char s1[100],s2[100];
	gets(s1);
	gets(s2);
	squeeze(s1,s2);
	printf("%s",s1);
	return 0;
} 
