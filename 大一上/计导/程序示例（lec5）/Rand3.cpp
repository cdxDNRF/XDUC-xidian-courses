#include <stdio.h>
#include <stdlib.h>
#include <time.h>
int main(){
    int i, low=10, high=30;
    srand( time(NULL) );
    for( i = 0; i < 10; i++ )	
        printf( "%d; ",  low+(rand()%(high-low+1)));
    printf( "\n" );
    return 0;
}

