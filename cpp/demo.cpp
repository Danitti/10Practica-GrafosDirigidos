#include "dirigidos.hpp"
#include <iostream>
#include <string>
int main(int argc, char** argv) {
    Adyacencia g{{1,2},{3},{3},{4},{}};
    std::cout << std::boolalpha;
    std::cout << "Orden 0,1,2,3,4: " << orden_valido(g,{0,1,2,3,4}) << '\n';
    std::cout << "Orden 0,2,1,3,4: " << orden_valido(g,{0,2,1,3,4}) << '\n';
    std::cout << "Orden 0,1,3,2,4: " << orden_valido(g,{0,1,3,2,4}) << '\n';
    std::cout << "Dependencia circular: " << hay_dependencia_circular(g) << '\n';
    auto con_ciclo=g; con_ciclo[4].push_back(1);
    std::cout << "Al anadir 4 -> 1: " << hay_dependencia_circular(con_ciclo) << '\n';
    if (argc>1 && std::string(argv[1]) == "--ampliacion") {
        auto plan=planificar_tandas(g);
        for (int i=0; i<static_cast<int>(plan->size()); ++i) {
            std::cout << "Tanda " << i+1 << ':';
            for (int u : (*plan)[i]) std::cout << ' ' << u;
            std::cout << '\n';
        }
        std::cout << "Plan con ciclo: " << (planificar_tandas(con_ciclo) ? "existe" : "imposible") << '\n';
    }
}
