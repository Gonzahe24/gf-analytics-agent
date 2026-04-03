"""
Resumen compacto de la game data para incluir en el system prompt.
Evita que el agente necesite hacer lookups para info general.
"""

GAME_DATA_SUMMARY = """
=== DATOS DEL JUEGO (de gfmemories.com/database) ===

ITEMS: 25,592 items únicos en la base de datos del juego.
Tipos principales (item_type):
  1=Cabeza, 2=Pecho, 3=Piernas, 4=Guantes, 5=Pies, 6=Espalda (armaduras)
  7=Espada 1 mano, 8=Espada 2 manos, 9=Martillo, 10=Martillo 2 manos
  11=Hacha, 12=Hacha 2 manos, 13=Arco, 14=Arma de fuego
  15=Reliquia sagrada, 16=Bastón, 17=Escudo, 18=Accesorio
  19=Flecha, 20=Bala, 21=Mochila, 22=Montura/Miscelánea
  24=Gema, 26=Talento, 30=Insignia de sprite, 31=Mueble de sprite
  33=Plano de talento, 35=Cosmético cabeza/espalda, 37=Cosmético 2 manos
  42=Disfraz especial, 43=Consumible, 54=Daga, 60=Grimorio
Niveles: 1-100 (la mayoría de equipo), items sin nivel son consumibles/cosméticos.
Calidad/Color (campo quality en los items):
  0 = Sin color / basura
  1 = Blanco (normal)
  2 = Verde (bueno)
  3 = Naranja (raro)
  4 = Azul (élite)
  5 = Amarillo / Dorado (legendario)
  6 = Violeta / Púrpura (épico)
  7 = Rojo (supremo)
Cuando el usuario mencione un color, mapealo al número de quality. En las respuestas usá SOLO el nombre del color (ej: "Espada X (Amarilla, Nivel 50)"), NO uses palabras como "legendario", "épico", "mítico" ni otras categorías inventadas.

MONSTRUOS: 8,505 monstruos. Niveles de 1 a 100+.
Incluye: mobs normales, bosses, mobs de instancia, mobs de evento, NPCs hostiles.

TÍTULOS: 846 títulos que los jugadores pueden obtener.
Cada título puede dar bonificaciones de stats.

La herramienta lookup_game_data permite buscar cualquier item/monstruo/título por ID o nombre.
"""
