import sys
from dirigidos import orden_valido, hay_dependencia_circular, planificar_tandas

g = [[1, 2], [3], [3], [4], []]
print('Orden 0,1,2,3,4:', orden_valido(g, [0, 1, 2, 3, 4]))
print('Orden 0,2,1,3,4:', orden_valido(g, [0, 2, 1, 3, 4]))
print('Orden 0,1,3,2,4:', orden_valido(g, [0, 1, 3, 2, 4]))
print('Dependencia circular:', hay_dependencia_circular(g))
con_ciclo = [v[:] for v in g]
con_ciclo[4].append(1)
print('Al añadir 4 -> 1:', hay_dependencia_circular(con_ciclo))
if '--ampliacion' in sys.argv:
    print('Tandas:', planificar_tandas(g))
    print('Tandas con ciclo:', planificar_tandas(con_ciclo))
