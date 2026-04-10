#include <stdio.h>
int main(){
	int a[]={1,2,3,4,5,6,7,8,9,0};
	int n=5;//n=10;
	int i=0;
	for(i=0;i<10;i++){
		if(a[i]==n)break;
	}
	if(i<10)
		printf("pos=%d\n",i);
	else
		printf("pos=-1\n");

	return 0;
}

