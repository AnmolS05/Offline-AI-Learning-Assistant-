/* Minimal OpenMP + math linking sanity check for Plan 1.1. */
#include <math.h>
#include <omp.h>
#include <stdio.h>

int main(void) {
    int max_threads = omp_get_max_threads();
    double sum = 0.0;
    #pragma omp parallel for reduction(+:sum)
    for (int i = 1; i <= 1000; i++) {
        sum += sqrt((double)i);
    }
    printf("OpenMP OK: max_threads=%d checksum=%.2f\n", max_threads, sum);
    return 0;
}
