#include <stdio.h>
#include <math.h>

int main() {
	int n, m[10000], t;
	scanf("%d", n);
	for (int i = 1; i <= n; i++) {
		scanf("%d", &m[i]);
	}
	for (int i = 1; i <= n; i++) {
		for (int k = 1; k <= n; k++) {

			t = abs(m[1] - m[2]);
			int x = abs(m[i] - m[k + 1]);

			if (t == x) {

				t = x;
				printf("%d", t);
			} else if (t != x) {

				printf("no");
			}
		}
	}
	return 0;
}


