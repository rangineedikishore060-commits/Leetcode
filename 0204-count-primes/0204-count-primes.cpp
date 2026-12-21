class Solution {
public:
    int countPrimes(int n) {
        if (n <= 2) return 0;

        int half = n / 2;
        vector<bool> isPrime(half, true);
        int cnt = 1;

        for (int i = 1; i < half; ++i) {
            if (!isPrime[i]) continue;

            ++cnt;
            long long p = 2LL * i + 1;
            long long start = p * p;
            if (start >= n) continue;

            for (long long j = start / 2; j < half; j += p) {
                isPrime[j] = false;
            }
        }
        return cnt;
    }
};