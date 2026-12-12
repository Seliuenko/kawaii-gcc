// 期望: %qT is not a template / no type named
template <class T> struct Box { T v; };
int main() { Box<int>::nope x; return 0; }
