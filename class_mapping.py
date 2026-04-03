"""
Mapeo de class_id a nombres de clase de Grand Fantasia.
IDs extraídos del class_group de los items del juego.

Estructura: 4 clases base, cada una con 4 especializaciones.
Cada especialización tiene 2 tiers (avanzada y maestra).
"""

# class_id -> (nombre_es, nombre_en, clase_base)
CLASS_MAP = {
    # === GUERRERO (Fighter) ===
    # Tier 1 specializations
    1: ("Guerrero", "Fighter", "Guerrero"),
    2: ("Guerrero", "Fighter", "Guerrero"),
    # Tier 2
    3: ("Paladín", "Paladin", "Guerrero"),
    4: ("Caballero Sagrado", "Holy Knight", "Guerrero"),
    5: ("Berserker", "Berserker", "Guerrero"),
    6: ("Destructor", "Destroyer", "Guerrero"),
    7: ("Cazador de Sombras", "Shadow Hunter", "Guerrero"),
    8: ("Caballero de la Muerte", "Death Knight", "Guerrero"),
    # Tier 3
    17: ("Paladín M.", "Paladin M.", "Guerrero"),
    18: ("Caballero Sagrado M.", "Holy Knight M.", "Guerrero"),
    19: ("Berserker M.", "Berserker M.", "Guerrero"),
    20: ("Destructor M.", "Destroyer M.", "Guerrero"),
    # Tier 4
    32: ("Paladín GM", "Paladin GM", "Guerrero"),
    33: ("Caballero Sagrado GM", "Holy Knight GM", "Guerrero"),
    34: ("Berserker GM", "Berserker GM", "Guerrero"),
    35: ("Destructor GM", "Destroyer GM", "Guerrero"),
    # Tier 5
    40: ("Cruzado", "Crusader", "Guerrero"),
    41: ("Templario", "Templar", "Guerrero"),
    42: ("Ojo de Águila", "Hawkeye", "Guerrero"),
    43: ("Sombra del Viento", "Wind Shadow", "Guerrero"),

    # === CAZADOR (Hunter) ===
    9: ("Cazador", "Hunter", "Cazador"),
    10: ("Cazador", "Hunter", "Cazador"),
    11: ("Ranger", "Ranger", "Cazador"),
    12: ("Asesino", "Assassin", "Cazador"),
    13: ("Arquero Mecánico", "Mechanic Launcher", "Cazador"),
    14: ("Gladiador", "Gladiator", "Cazador"),
    21: ("Ranger M.", "Ranger M.", "Cazador"),
    22: ("Asesino M.", "Assassin M.", "Cazador"),
    23: ("Arquero Mecánico M.", "Mechanic Launcher M.", "Cazador"),
    24: ("Gladiador M.", "Gladiator M.", "Cazador"),
    36: ("Ranger GM", "Ranger GM", "Cazador"),
    37: ("Asesino GM", "Assassin GM", "Cazador"),
    38: ("Arquero Mecánico GM", "Mechanic Launcher GM", "Cazador"),
    39: ("Gladiador GM", "Gladiator GM", "Cazador"),
    44: ("Predador", "Predator", "Cazador"),
    45: ("Ninja", "Ninja", "Cazador"),
    46: ("Avatar", "Avatar", "Cazador"),
    47: ("Operador Mortal", "Deadly Operator", "Cazador"),

    # === MAGO (Spellcaster) ===
    15: ("Mago Brujo", "Warlock", "Mago"),
    16: ("Mago Elemental", "Elementalist", "Mago"),
    25: ("Hechicero", "Sorcerer", "Mago"),
    26: ("Nigromante", "Necromancer", "Mago"),

    # === SACERDOTE (Priest) ===
    27: ("Sacerdote", "Priest", "Sacerdote"),
    28: ("Clérigo", "Cleric", "Sacerdote"),
}

# Aliases para búsqueda (el usuario puede escribir cualquiera de estos)
CLASS_ALIASES = {
    "guerrero": [1, 2, 3, 4, 5, 6, 7, 8, 17, 18, 19, 20, 32, 33, 34, 35, 40, 41, 42, 43],
    "fighter": [1, 2, 3, 4, 5, 6, 7, 8, 17, 18, 19, 20, 32, 33, 34, 35, 40, 41, 42, 43],
    "paladin": [3, 17, 32, 40],
    "paladín": [3, 17, 32, 40],
    "caballero sagrado": [4, 18, 33, 41],
    "holy knight": [4, 18, 33, 41],
    "berserker": [5, 19, 34, 42],
    "destructor": [6, 20, 35, 43],
    "destroyer": [6, 20, 35, 43],
    "caballero de la muerte": [7, 8],
    "death knight": [7, 8],
    "cruzado": [40],
    "templario": [41],
    "ojo de águila": [42],
    "hawkeye": [42],
    "sombra del viento": [43],

    "cazador": [9, 10, 11, 12, 13, 14, 21, 22, 23, 24, 36, 37, 38, 39, 44, 45, 46, 47],
    "hunter": [9, 10, 11, 12, 13, 14, 21, 22, 23, 24, 36, 37, 38, 39, 44, 45, 46, 47],
    "ranger": [11, 21, 36, 44],
    "asesino": [12, 22, 37, 45],
    "assassin": [12, 22, 37, 45],
    "ninja": [45],
    "predador": [44],
    "predator": [44],
    "gladiador": [14, 24, 39, 47],
    "gladiator": [14, 24, 39, 47],
    "arquero": [13, 23, 38, 46],

    "mago": [15, 16, 25, 26],
    "spellcaster": [15, 16, 25, 26],
    "brujo": [15],
    "warlock": [15],
    "hechicero": [25],
    "sorcerer": [25],
    "nigromante": [26],
    "necromancer": [26],
    "elemental": [16],
    "elementalist": [16],

    "sacerdote": [27, 28],
    "priest": [27, 28],
    "clérigo": [28],
    "cleric": [28],
}


def get_class_ids(class_name: str) -> list[int]:
    """Dado un nombre de clase, devuelve los class_ids que matchean."""
    name_lower = class_name.lower().strip()

    # Exact match in aliases
    if name_lower in CLASS_ALIASES:
        return CLASS_ALIASES[name_lower]

    # Partial match
    for alias, ids in CLASS_ALIASES.items():
        if name_lower in alias or alias in name_lower:
            return ids

    return []


def get_class_name(class_id: int) -> str:
    """Dado un class_id, devuelve el nombre de la clase."""
    entry = CLASS_MAP.get(class_id)
    if entry:
        return entry[0]
    return f"Clase {class_id}"
