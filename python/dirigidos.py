from collections import deque

# Repaso de caminos mínimos con pesos: ver dijkstra.py, con explicación y ejemplo.


def grados_entrada(ady):
    """Ya hecha: número de dependencias pendientes de cada tarea."""
    entrada = [0] * len(ady)
    for sucesoras in ady:
        for v in sucesoras:
            entrada[v] += 1
    return entrada


def orden_valido(ady: list[list], orden: list[int]):
    """orden es una permutación de 0..V-1. No modificar los argumentos."""
    # Coste pedido: tiempo O(len(ady)+m); memoria adicional O(len(ady)) (no corresponde con esta implementación).
    # m = número total de dependencias, sumando las longitudes de las listas de ady.
    # len(ady) es el número de tareas. Referencia: diapositivas, página 15; pendiente de completar.
    
    posicion = [0] * len(ady)
    
    for i, tarea in enumerate(orden):
        posicion[tarea] = i
        
        for tarea in range(len(ady)):
            for sucesora in ady[tarea]:
                if posicion[tarea] >= posicion[sucesora]:
                    return False
    
    return True
            
    


def hay_dependencia_circular(ady):
    """True si hay un ciclo en cualquier componente; False en caso contrario."""
    # Coste pedido: tiempo O(len(ady)+m); memoria adicional O(len(ady)) (no corresponde con esta implementación).
    # m = número total de dependencias, sumando las longitudes de las listas de ady.
    # len(ady) es el número de tareas. Referencia: diapositivas, página 15; pendiente de completar.
    pendientes = grados_entrada(ady)
    disponibles = deque(u for u in range(len(ady)) if pendientes[u] == 0)
    terminadas = 0
    # TODO: procesar la cola; actualizar pendientes de cada sucesora.
    # Una sucesora solo puede entrar cuando ya han terminado TODAS sus predecesoras.
    
    while disponibles:
        tarea = disponibles.popleft()
        terminadas += 1
        
        for sucesora in ady[tarea]:
            pendientes[sucesora] -= 1
            if pendientes[sucesora] == 0:
                disponibles.append(sucesora)
    
    return terminadas != len(ady)


def planificar_tandas(ady):
    """AMPLIACIÓN: lista de tandas, o None si hay un ciclo. Vacío -> []."""
    # Coste pedido: tiempo O(len(ady)+m); memoria adicional O(len(ady)) (no corresponde con esta implementación).
    # m = número total de dependencias, sumando las longitudes de las listas de ady.
    # len(ady) es el número de tareas. Referencia: diapositivas, página 15; pendiente de completar.
    # Todas las tareas duran una unidad y hay recursos ilimitados.
    # TODO: procesar solo la cola inicial de cada tanda; no ordenar las tandas.
    raise NotImplementedError
