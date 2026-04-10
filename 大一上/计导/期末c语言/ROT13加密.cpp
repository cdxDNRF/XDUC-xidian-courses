#include <stdio.h>

int main(){
	char a[100];
	gets(a);
	for(int i=0;a[i]!='\0';i++){
		if(a[i]>='a'&&a[i]<='m'){
			a[i]=a[i]+13;
		}
		else if(a[i]>'m'&&a[i]<='z'){
			a[i]=a[i]-13;
		}
		else if(a[i]>='A'&&a[i]<='M'){
			a[i]=a[i]+13;
		}
		else if(a[i]>'M'&&a[i]<='Z'){
			a[i]=a[i]-13;
		}
	}
	puts(a); 
	return 0;
}






/*void jiami(char *str) {
    int i = 0;
    while (str[i] != '\0') {
        if ((str[i] >= 'a' && str[i] <= 'z')) {
            if (str[i] > 'm') {
                str[i] = str[i] - 13;
            } else {
                str[i] = str[i] + 13;
            }
        } else if ((str[i] >= 'A' && str[i] <= 'Z')) {
            if (str[i] > 'M') {
                str[i] = str[i] - 13;
            } else {
                str[i] = str[i] + 13;
            }
        }
        i++;
    }
}

int main() {
    char str[61]; // ×î¶à60¸ö×Ö·û + '\0'
    fgets(str, 61, stdin);
    jiami(str);
    printf("%s\n", str);
    return 0;
}*/

