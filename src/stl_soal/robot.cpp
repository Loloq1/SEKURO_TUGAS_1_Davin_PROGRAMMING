#include <bits/stdc++.h>
using namespace std;

int main() {
   
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);

    int n;
    cin >> n;

    vector<int> x(n), c(n);
    for (int i = 0; i < n; i++) cin >> x[i];
    for (int i = 0; i < n; i++) cin >> c[i];

    
    vector<pair<int, int>> paket(n);
    for (int i = 0; i < n; i++) {
        paket[i] = {x[i], c[i]};  
    }

    sort(paket.begin(), paket.end());

    
    map<int, bool> sudahambil;

    int total = 0;

    for (int i = 0; i < n; i++) {
        int kategori = paket[i].second;

        if (!sudahambil[kategori]) {
            sudahambil[kategori] = true; 
            total++;
        }
    }

    cout << total << endl;

    return 0;
}