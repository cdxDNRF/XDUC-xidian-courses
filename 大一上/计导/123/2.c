#include <stdio.h>

int main() {
	int n;
	scanf("%d", &n);
	if (n > 999 || n < 100)
		printf("-1");
	else {

		int a, b, c;
		a = n / 100;
		b = (n / 10) % 10;
		c = n % 10;
		if (n == a * a * a + b * b * b + c * c * c) {

			printf("YES");
		} else {

			printf("NO");
		}
	}
//	printf("%d %d %d", a, b, c);
	return 0;
}