// 期望: no matching function for call to
#include <string>
void g(int) {}
int main() { g("x"); return 0; }
