#!/usr/bin/env python3
"""Piezas del 9 al 20 de diciembre.

Uso: FOTO_ENSALADA=cuadro.jpg python3 agente/piezas_diciembre.py CARPETA_FOTOS
  FOTO_ENSALADA: un cuadro del reel de la arepa de ensalada de pollo (segundo 22).
Las piezas que se repiten de semanas anteriores no se vuelven a generar.
"""
import os
from piezas_semana import estado, feed

ens = os.environ['FOTO_ENSALADA']
estado('2026-12-09-a.jpg', ens, 'ESTA NOCHE', 'Ensalada de pollo',
       ['Pollo, papa y zanahoria', 'dentro de la arepa recién hecha'], '$190', centro=(0.5, 0.25))
feed('2026-12-11-a.jpg', 'arepa-carne-mechada.jpg', 'LA MÁS PEDIDA', 'Carne mechada', 'Desmechada a mano y bien jugosa', centro=(0.3, 0.45))
feed('2026-12-12-a.jpg', 'papas-y-salsas.jpg', 'FIN DE AÑO', 'Para compartir', 'Tequeños, papas, empanadas y salsas', centro=(0.5, 0.55))
estado('2026-12-13-b.jpg', 'arepa-jamon-y-queso.jpg', 'DOMINGO', 'Jamón y queso',
       ['La clásica, con queso', 'rallado bien abundante'], '$170', centro=(0.5, 0.4))
estado('2026-12-15-a.jpg', 'arepa-carne-mechada.jpg', 'MEDIODÍA', 'Arepa rellena',
       ['Carne, pollo, cerdo o jamón', 'siempre con queso'], '$170', centro=(0.25, 0.5))
feed('2026-12-15-b.jpg', 'tequenos.jpg', 'FIN DE AÑO', 'Tequeños', 'Para la mesa de las fiestas', centro=(0.5, 0.45))
feed('2026-12-16-a.jpg', ens, 'PARA EL CALOR', 'Ensalada de pollo', 'Pollo, papa y zanahoria, bien fresquita', centro=(0.5, 0.25))
estado('2026-12-16-b.jpg', 'papas-y-salsas.jpg', 'PARA PICAR', 'Papas y guasacaca',
       ['Papas fritas $80', 'Guasacaca casera $120'], None, centro=(0.55, 0.5))
feed('2026-12-18-a.jpg', 'arepa-jamon-y-queso.jpg', 'LA CLÁSICA', 'Jamón y queso', 'Simple, calentita y abundante', centro=(0.5, 0.4))
print('Listo')
