#include<stdio.h>
int main(){
	char z[100];
	char a[100]={0};
	gets(z);
	int k=0;
	for(int i=0;z[i];i++)
	{
		char c=z[i];
		if(z[i]!='*'){
			a[k++]=c;
		}
	}
	for(int i=0;a[i];i++){
		int l;
		for(int j=i+1;a[j];j++){
			if(a[j]<a[i]){
				l=a[j];
				a[j]=a[i];
				a[i]=l;
			}
		}
	}
	puts(a);
	return 0;
} 
/*#include <stdio.h>
#include <string.h>

int main() {
    char input[101];
    gets(input);
    input[strcspn(input, "\n")] = 0; // ÒÆ³ıÊäÈëÄ©Î²µÄ»»ĞĞ·û

    char result[101];
    int j = 0;
    for (int i = 0; i < strlen(input); i++) {
        if (input[i] != '*') {
            result[j++] = input[i];
        }
    }
    result[j] = '\0';

    int n = strlen(result);
    for (int i = 0; i < n - 1; i++) {
        for (int k = i + 1; k < n; k++) {
            if (result[i] > result[k]) {
                char temp = result[i];
                result[i] = result[k];
                result[k] = temp;
            }
        }
    }

    printf("%s\n", result);

    return 0;
}
*/
