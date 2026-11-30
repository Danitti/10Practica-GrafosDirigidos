import itertools
import random
import unittest
from dirigidos import orden_valido, hay_dependencia_circular, planificar_tandas

GRAFO = [[1, 2], [3], [3], [4], []]


class PruebasObligatorias(unittest.TestCase):
    def test_dos_ordenes_validos(self):
        self.assertTrue(orden_valido(GRAFO, [0, 1, 2, 3, 4]))
        self.assertTrue(orden_valido(GRAFO, [0, 2, 1, 3, 4]))

    def test_esperar_a_todas(self):
        self.assertFalse(orden_valido(GRAFO, [0, 1, 3, 2, 4]))

    def test_dependencia_final_invertida(self):
        self.assertFalse(orden_valido(GRAFO, [0, 1, 2, 4, 3]))

    def test_independientes(self):
        self.assertTrue(orden_valido([[], [], []], [2, 0, 1]))
        self.assertFalse(hay_dependencia_circular([[], [], []]))

    def test_dag_con_union(self):
        self.assertFalse(hay_dependencia_circular(GRAFO))

    def test_ciclo(self):
        self.assertTrue(hay_dependencia_circular([[1], [2], [0]]))

    def test_ciclo_desconectado(self):
        self.assertTrue(hay_dependencia_circular([[1], [], [3], [2], []]))

    def test_lazo(self):
        self.assertTrue(hay_dependencia_circular([[0]]))
        self.assertFalse(orden_valido([[0]], [0]))

    def test_vacio(self):
        self.assertTrue(orden_valido([], []))
        self.assertFalse(hay_dependencia_circular([]))

    def test_no_modifica(self):
        g = [v[:] for v in GRAFO]
        orden = [0, 2, 1, 3, 4]
        self.assertTrue(orden_valido(g, orden))
        self.assertFalse(hay_dependencia_circular(g))
        self.assertEqual(g, GRAFO)
        self.assertEqual(orden, [0, 2, 1, 3, 4])

    def test_cadena_larga_y_ciclo_final(self):
        n = 100000
        g = [[u + 1] for u in range(n - 1)] + [[]]
        self.assertTrue(orden_valido(g, list(range(n))))
        self.assertFalse(hay_dependencia_circular(g))
        g[-1].append(n - 2)
        self.assertTrue(hay_dependencia_circular(g))

    def test_grafos_pequenos_oraculo_permutaciones(self):
        rng = random.Random(10024)
        for _ in range(60):
            n = rng.randint(1, 6)
            arcos = [(u, v) for u in range(n) for v in range(n) if rng.random() < .16]
            g = [[] for _ in range(n)]
            for u, v in arcos:
                g[u].append(v)
            existe = False
            for orden in itertools.permutations(range(n)):
                pos = {u: i for i, u in enumerate(orden)}
                esperado = all(pos[u] < pos[v] for u, v in arcos)
                self.assertEqual(orden_valido(g, orden), esperado)
                existe |= esperado
            self.assertEqual(hay_dependencia_circular(g), not existe)


class PruebasTandas(unittest.TestCase):
    def test_bifurcacion_y_union(self):
        self.assertEqual(planificar_tandas(GRAFO), [[0], [1, 2], [3], [4]])

    def test_no_procesar_nuevas_en_la_misma_tanda(self):
        self.assertEqual(planificar_tandas([[1], [2], []]), [[0], [1], [2]])

    def test_tres_predecesoras(self):
        self.assertEqual(planificar_tandas([[3], [3], [3], []]), [[0, 1, 2], [3]])

    def test_orden_fifo_sin_ordenar(self):
        self.assertEqual(planificar_tandas([[2], [3], [5], [4], [], []]),
                         [[0, 1], [2, 3], [5, 4]])

    def test_ciclo_aunque_haya_parte_ejecutable(self):
        self.assertIsNone(planificar_tandas([[1], [], [3], [2]]))

    def test_vacio_aislados_y_lazo(self):
        self.assertEqual(planificar_tandas([]), [])
        self.assertEqual(planificar_tandas([[], [], []]), [[0, 1, 2]])
        self.assertIsNone(planificar_tandas([[0]]))

    def test_no_modifica(self):
        g = [v[:] for v in GRAFO]
        planificar_tandas(g)
        self.assertEqual(g, GRAFO)

    def test_multiples_ramas_y_union_tardia(self):
        self.assertEqual(planificar_tandas([[2, 3], [3], [4], [5], [5], []]),
                         [[0, 1], [2, 3], [4], [5]])


if __name__ == '__main__':
    unittest.main()
