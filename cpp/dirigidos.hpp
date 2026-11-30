#pragma once
#include <vector>
#include <queue>
#include <optional>
#include <stdexcept>
using Adyacencia = std::vector<std::vector<int>>;
using Tandas = std::vector<std::vector<int>>;

inline std::vector<int> grados_entrada(const Adyacencia& ady) {
    std::vector<int> entrada(ady.size(), 0);
    for (const auto& sucesoras : ady)
        for (int v : sucesoras) ++entrada[v];
    return entrada;
}

inline bool orden_valido(const Adyacencia& ady, const std::vector<int>& orden) {
    // TODO: orden es una permutacion de 0..V-1. No modificar los argumentos.
    (void)ady; (void)orden;
    throw std::logic_error("TODO orden_valido");
}

inline bool hay_dependencia_circular(const Adyacencia& ady) {
    auto pendientes = grados_entrada(ady);
    std::queue<int> disponibles;
    for (int u=0; u<static_cast<int>(ady.size()); ++u)
        if (pendientes[u] == 0) disponibles.push(u);
    int terminadas = 0;
    // TODO: procesar la cola y actualizar todas las dependencias pendientes.
    (void)terminadas;
    throw std::logic_error("TODO hay_dependencia_circular");
}

inline std::optional<Tandas> planificar_tandas(const Adyacencia& ady) {
    // AMPLIACION: devolver nullopt si hay ciclo; Tandas{} para el grafo vacio.
    // Una unidad por tarea y recursos ilimitados. No ordenar las tandas.
    (void)ady;
    throw std::logic_error("TODO planificar_tandas");
}
