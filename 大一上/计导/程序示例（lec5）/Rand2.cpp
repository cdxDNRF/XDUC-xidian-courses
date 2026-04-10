#include <stdio.h>
#include <stdlib.h>
#include <time.h>
int main(){
    int i;
    printf( "Five numbers generated as follows:\n" );
    srand( time(NULL) );
    for( i = 0; i < 5; i++ )	
        printf( "%d; ", rand() );
    printf( "\n" );
    return 0;
}

