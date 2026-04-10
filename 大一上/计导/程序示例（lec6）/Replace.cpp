/*题目描述:设原始字符串为s，将s中的字符串d全部用字符串r替换，输出替换后的字符串 t。设s, d, r 字符串长度均小于100。 
输入说明：输入共三行数据：第一行表示原始字符串s，第二行表示将被替换掉的串d，第三行表示替换串r。
输出说明：输出替换后的字符串t。
输入样例：
this is a string is a string.
is
xyz

输出样例：
thxyz xyz a string xyz a string.
*/ 



#include<stdio.h>
#include<string.h>

int main()
{
	char src[100],dst[100]={0},s1[100],s2[100];
	char *p=src;
	int len1,len2;
	
	// 输入字符串 
	gets(src);
	gets(s1);
	gets(s2);
	
	len1 = strlen(s1);
	len2 = strlen(s2);
	
	int i = 0;  //记录复制到dst中哪个位置 
	 
	while(*p) 
	{
		if(*p!=s1[0]) // 判断是否和s1首字母相同 
		{
			dst[i] = *p;
			p++;
			i++; 
		}
		else
		{
			int j;
			for(j=1;j<len1;j++) // 判断是否和s1重合 
			{
				if (*(p+j) != s1[j])
					break;
			}
			
			if(j==len1) // 重合 
			{
				for(int t=0;t<len2;t++) 
				{
					dst[i] = s2[t];
					i++; 
				}
				p = p + len1;
			}
			else // 不重合 
			{
				for(int t=0;t<j;t++) 
				{
					dst[i] = *p;
					i++;
					p++;
				}				
			} 
			
		}
	}
	
	puts(dst);
	
	
	return 0;		
}
