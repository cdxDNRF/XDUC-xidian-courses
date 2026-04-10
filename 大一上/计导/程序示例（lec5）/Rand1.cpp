#include <stdio.h>
#include <stdlib.h>

int main(){
	int i;
	printf( "The RAND_MAX is %d.\n", RAND_MAX );
    printf( "Five numbers generated as follows:\n" );
	for(i=0;i<5;i++)
		printf("%d ",rand());
	printf("\n");

	return 0;
}
