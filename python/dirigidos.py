from collections import deque


def grados_entrada(ady):
    """Ya hecha: número de dependencias pendientes de cada tarea."""
    entrada = [0] * len(ady)
    for sucesoras in ady:
        for v in sucesoras:
            entrada[v] += 1
    return entrada


def orden_valido(ady, orden):
    """orden es una permutación de 0..V-1. No modificar los argumentos."""
    # TODO: construir posicion y comprobar todas las dependencias u -> v.
    raise NotImplementedError


def hay_dependencia_circular(ady):
    """True si hay un ciclo en cualquier componente; False en caso contrario."""
    pendientes = grados_entrada(ady)
    disponibles = deque(u for u in range(len(ady)) if pendientes[u] == 0)
    terminadas = 0
    # TODO: procesar la cola; actualizar pendientes de cada sucesora.
    # Una sucesora solo puede entrar cuando ya han terminado TODAS sus predecesoras.
    raise NotImplementedError


def planificar_tandas(ady):
    """AMPLIACIÓN: lista de tandas, o None si hay un ciclo. Vacío -> []."""
    # Todas las tareas duran una unidad y hay recursos ilimitados.
    # TODO: procesar solo la cola inicial de cada tanda; no ordenar las tandas.
    raise NotImplementedError
