#include "dirigidos.hpp"
#include <cassert>
#include <iostream>
#include <string>
#include <numeric>
int main(int argc, char** argv) {
    Adyacencia g{{1,2},{3},{3},{4},{}};
    assert(orden_valido(g,{0,1,2,3,4}));
    assert(orden_valido(g,{0,2,1,3,4}));
    assert(!orden_valido(g,{0,1,3,2,4}));
    assert(!orden_valido(g,{0,1,2,4,3}));
    assert(!hay_dependencia_circular(g));
    assert(hay_dependencia_circular({{1},{2},{0}}));
    assert(hay_dependencia_circular({{1},{},{3},{2},{}}));
    assert(hay_dependencia_circular({{0}}));
    assert(!orden_valido({{0}},{0}));
    assert(orden_valido({},{}) && !hay_dependencia_circular({}));
    assert(orden_valido({{},{},{}},{2,0,1}));
    assert(!hay_dependencia_circular({{},{},{}}));
    assert((g == Adyacencia{{1,2},{3},{3},{4},{}}));
    int n=100000;
    Adyacencia cadena(n);
    for (int u=0; u<n-1; ++u) cadena[u].push_back(u+1);
    std::vector<int> orden(n); std::iota(orden.begin(),orden.end(),0);
    assert(orden_valido(cadena,orden));
    assert(!hay_dependencia_circular(cadena));
    cadena[n-1].push_back(n-2);
    assert(hay_dependencia_circular(cadena));
    std::cout << "OK: ejercicios obligatorios" << std::endl;
    if (argc>1 && std::string(argv[1]) == "--ampliacion") {
        auto plan=planificar_tandas(g);
        assert(plan && (*plan == Tandas{{0},{1,2},{3},{4}}));
        assert((planificar_tandas({{1},{2},{}}).value() == Tandas{{0},{1},{2}}));
        assert((planificar_tandas({{3},{3},{3},{}}).value() == Tandas{{0,1,2},{3}}));
        assert((planificar_tandas({{2},{3},{5},{4},{},{}}).value() == Tandas{{0,1},{2,3},{5,4}}));
        assert(!planificar_tandas({{1},{},{3},{2}}));
        assert(!planificar_tandas({{0}}));
        assert(planificar_tandas({}).value().empty());
        assert((planificar_tandas({{},{},{}}).value() == Tandas{{0,1,2}}));
        assert((planificar_tandas({{2,3},{3},{4},{5},{5},{}}).value() == Tandas{{0,1},{2,3},{4},{5}}));
        assert((g == Adyacencia{{1,2},{3},{3},{4},{}}));
        std::cout << "OK: ampliacion de tandas" << std::endl;
    }
}
