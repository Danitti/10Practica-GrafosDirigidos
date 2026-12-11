"""Práctica 10: repaso de Dijkstra solicitado para preparar el examen.

Calcula el camino de menor SUMA DE PESOS desde un origen a cada vértice.
Los pesos deben ser no negativos; puede haber ciclos y pesos cero.

Representación: ady[actual] contiene pares (vecino, peso). Por ejemplo,
ady[0] = [(1, 4), (2, 1)] representa 0 -> 1 con peso 4 y 0 -> 2 con peso 1.
En un grafo no dirigido habría que guardar también los pares inversos.

Cómo hacerlo:
1. Distancias a infinito, salvo distancia[origen] = 0; padres a -1.
2. Guardar (distancia, vértice) en un heap mínimo de heapq.
3. Sacar el pendiente con menor distancia. Descartarlo si su entrada es antigua.
4. Para cada vecino, sumar el peso a la distancia actual. Si mejora la mejor
   distancia conocida, actualizar distancia/padre y meter la mejora en el heap.

En BFS basta descubrir una vez cada vértice porque cada paso añade 1.
Aquí una ruta posterior puede ser más barata: no se marca como definitivo al
meterlo en el heap. Por eso se permiten mejoras y se descartan entradas antiguas.
Con pesos no negativos, cuando sale su distancia vigente, esta ya es mínima.

Adaptación didáctica a partir del apartado 8 de TEMA 06 - Código/README.md
(BFS, pesos y montículo), la condición de pesos de Apuntes/Tema 06/README.md
y el uso de heapq de la Práctica 6. El desarrollo de abajo es material de repaso
añadido, con comentarios para seguir el algoritmo.

Ejecutar desde esta carpeta: python3 dijkstra.py
"""

# Importa la extracción del mínimo y la inserción que mantienen la propiedad del heap.
from heapq import heappop, heappush
# Importa infinito para representar distancias a las que todavía no se puede llegar.
from math import inf


# Define Dijkstra sobre listas de pares vecino-peso, con pesos no negativos.
def dijkstra(ady, origen):
    """Devuelve (distancia, padre) sin modificar la lista de adyacencia.

    distancia guarda el coste mínimo; inf significa que no se puede llegar.
    padre guarda el vértice anterior del camino; -1 para origen e inalcanzables.
    Los vecinos deben ser índices válidos de ady y los pesos, números finitos.
    """
    # Tiempo: O(len(ady)+m log(m+1)); memoria adicional O(len(ady)+m).
    # m = número de aristas dirigidas guardadas, sumando las longitudes de ady.
    # En grafos simples, también se expresa O((len(ady)+m) log(len(ady)+1)).
    # El heap puede guardar varias entradas por vértice: su memoria puede ser O(m).
    # Comprueba que el número del origen sea un índice válido de la lista de adyacencia.
    if not 0 <= origen < len(ady):
        # Rechaza un origen que no corresponde a ningún vértice del grafo.
        raise ValueError("El origen debe ser un índice válido de ady")
    # Recorre todas las listas de vecinos para validar los pesos antes de empezar el algoritmo.
    for vecinos in ady:
        # Lee el peso de cada arista e ignora aquí su destino mediante el nombre _.
        for _, peso in vecinos:
            # Comprueba si se ha recibido un peso negativo.
            if peso < 0:
                # Rechaza ese peso porque Dijkstra necesita pesos no negativos para garantizar distancias mínimas.
                raise ValueError("Dijkstra necesita pesos no negativos")

    # Inicializa todos los costes a infinito para representar vértices aún inalcanzables.
    distancia = [inf] * len(ady)
    # Inicializa los padres a -1 para indicar que no se ha descubierto ningún predecesor.
    padre = [-1] * len(ady)
    # Fija en cero el coste de llegar desde el origen a sí mismo.
    distancia[origen] = 0
    # Crea el heap mínimo con el origen como primer pendiente y coste cero.
    pendientes = [(0, origen)]

    # Continúa mientras existan propuestas de caminos en el heap.
    while pendientes:
        # Extrae la propuesta de menor coste y separa su distancia y su vértice.
        distancia_actual, actual = heappop(pendientes)

        # Una mejora no borra la entrada vieja del heap. Cuando salga, se ignora.
        # Comprueba si la propuesta extraída quedó anticuada porque después se encontró un camino mejor.
        if distancia_actual != distancia[actual]:
            # Descarta esa entrada antigua sin volver a explorar sus aristas.
            continue

        # Recorre los destinos y pesos de las aristas que salen del vértice actual.
        for vecino, peso in ady[actual]:
            # Calcula cuánto costaría llegar al vecino pasando por el vértice actual.
            nueva_distancia = distancia_actual + peso
            # Relajar la arista: ¿pasar por actual mejora el camino a vecino?
            # Comprueba si ese camino mejora estrictamente el mejor coste conocido del vecino.
            if nueva_distancia < distancia[vecino]:
                # Guarda el nuevo coste mínimo provisional para el vecino.
                distancia[vecino] = nueva_distancia
                # Recuerda el vértice actual como paso anterior de ese camino mejorado.
                padre[vecino] = actual
                # Añade la nueva propuesta al heap; las propuestas antiguas se descartarán cuando salgan.
                heappush(pendientes, (nueva_distancia, vecino))

    # Devuelve los costes mínimos y los padres que permiten reconstruir los caminos.
    return distancia, padre


# Ejecuta el ejemplo únicamente cuando este archivo se lanza directamente, sin ejecutarlo al importarlo.
if __name__ == "__main__":
    # Empieza la lista de adyacencia del grafo dirigido con pesos que se usará en el ejemplo.
    ady = [
        # Guarda las dos aristas que salen de 0: a 1 con peso 4 y a 2 con peso 1.
        [(1, 4), (2, 1)],  # Desde 0: a 1 cuesta 4; a 2 cuesta 1.
        # Guarda la arista que sale de 1 hacia 3 con peso 1.
        [(3, 1)],
        # Guarda las aristas que salen de 2 hacia 1 y 3 con pesos 2 y 5.
        [(1, 2), (3, 5)],
        # Indica que del vértice 3 no sale ninguna arista.
        [],
        # Indica que del vértice 4 no sale ninguna arista; tampoco recibe ninguna en este ejemplo.
        [],                # El vértice 4 está aislado.
    # Cierra la construcción del grafo, con una lista de vecinos por cada vértice.
    ]
    # Calcula las distancias mínimas y los padres desde el vértice 0.
    distancia, padre = dijkstra(ady, 0)
    # Muestra el coste mínimo de llegar desde 0 a cada vértice; inf indica que no se puede llegar.
    print("Distancias desde 0:", distancia)  # [0, 3, 1, 4, inf]
    # Muestra el padre de cada vértice en los caminos mínimos encontrados.
    print("Padres:", padre)                  # [-1, 2, 0, 1, -1]

    # Reconstruir 0 -> 3 siguiendo padres hacia atrás, como en la Práctica 9.
    # Crea la lista en la que se reconstruirá el camino del ejemplo.
    camino = []
    # Elige el vértice 3 como destino del camino que se va a reconstruir.
    actual = 3
    # Comprueba que el destino sea alcanzable antes de seguir sus padres.
    if distancia[actual] != inf:
        # Retrocede por el camino hasta superar el origen, cuyo padre es -1.
        while actual != -1:
            # Añade el vértice actual; el camino se está construyendo desde el destino hacia atrás.
            camino.append(actual)
            # Retrocede al padre del vértice que se acaba de añadir.
            actual = padre[actual]
        # Invierte la lista para presentar el camino desde el origen hasta el destino.
        camino.reverse()
    # Muestra el camino mínimo reconstruido de 0 a 3.
    print("Camino mínimo de 0 a 3:", camino)  # [0, 2, 1, 3], coste 4.

    # Traza de las mejoras: 0 propone distancia[1]=4 y distancia[2]=1;
    # sale 2 y mejora distancia[1]=3, distancia[3]=6;
    # sale 1 con coste 3 y mejora distancia[3]=4.
    # Las entradas viejas (4, 1) y (6, 3) se descartan al sacarlas.
