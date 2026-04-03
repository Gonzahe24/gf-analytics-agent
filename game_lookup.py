"""
Lookup de datos del juego (items, monstruos, títulos).
Carga los JSONs scrapeados y permite buscar por ID o nombre.
"""

import json
from pathlib import Path
from class_mapping import get_class_ids

DATA_DIR = Path(__file__).parent / "game_data"

# Cargar lookups en memoria al importar
_item_lookup = {}
_monster_lookup = {}
_title_lookup = {}


def _load():
    global _item_lookup, _monster_lookup, _title_lookup
    if _item_lookup:
        return

    try:
        with open(DATA_DIR / "item_lookup.json", encoding="utf-8") as f:
            _item_lookup = json.load(f)
    except FileNotFoundError:
        pass

    try:
        with open(DATA_DIR / "monster_lookup.json", encoding="utf-8") as f:
            _monster_lookup = json.load(f)
    except FileNotFoundError:
        pass

    try:
        with open(DATA_DIR / "title_lookup.json", encoding="utf-8") as f:
            _title_lookup = json.load(f)
    except FileNotFoundError:
        pass


def lookup_item(item_id: int) -> dict | None:
    _load()
    return _item_lookup.get(str(item_id))


def lookup_monster(monster_id: int) -> dict | None:
    _load()
    return _monster_lookup.get(str(monster_id))


def lookup_title(title_id: int) -> dict | None:
    _load()
    return _title_lookup.get(str(title_id))


def search_items(query: str, limit: int = 20) -> list[dict]:
    """Busca items por nombre (parcial, case-insensitive)."""
    _load()
    query_lower = query.lower()
    results = []
    for item_id, data in _item_lookup.items():
        name_en = (data.get("name_en") or "").lower()
        name_es = (data.get("name_es") or "").lower()
        if query_lower in name_en or query_lower in name_es:
            results.append({"item_id": int(item_id), **data})
            if len(results) >= limit:
                break
    return results


def search_monsters(query: str, limit: int = 20) -> list[dict]:
    """Busca monstruos por nombre (parcial, case-insensitive)."""
    _load()
    query_lower = query.lower()
    results = []
    for mid, data in _monster_lookup.items():
        name_en = (data.get("name_en") or "").lower()
        name_es = (data.get("name_es") or "").lower()
        if query_lower in name_en or query_lower in name_es:
            results.append({"id": int(mid), **data})
            if len(results) >= limit:
                break
    return results


def filter_monsters(map_query: str = None, min_level: int = None,
                    max_level: int = None, name_query: str = None,
                    limit: int = 50) -> list[dict]:
    """Filtra monstruos por mapa, rango de nivel y/o nombre."""
    _load()
    map_lower = map_query.lower() if map_query else None
    name_lower = name_query.lower() if name_query else None
    results = []
    for mid, data in _monster_lookup.items():
        # Filter by level
        lvl = data.get("level")
        if min_level is not None and (lvl is None or lvl < min_level):
            continue
        if max_level is not None and (lvl is None or lvl > max_level):
            continue

        # Filter by name
        if name_lower:
            name_en = (data.get("name_en") or "").lower()
            name_es = (data.get("name_es") or "").lower()
            if name_lower not in name_en and name_lower not in name_es:
                continue

        # Filter by map
        if map_lower:
            locations = data.get("locations", [])
            if not locations:
                continue
            found_in_map = False
            for loc in locations:
                map_en = (loc.get("map_en") or "").lower()
                map_es = (loc.get("map_es") or "").lower()
                if map_lower in map_en or map_lower in map_es:
                    found_in_map = True
                    break
            if not found_in_map:
                continue

        results.append({"id": int(mid), **data})
        if len(results) >= limit:
            break
    return results


def search_titles(query: str, limit: int = 50) -> list[dict]:
    """Busca títulos por nombre O por bonus/stat (parcial, case-insensitive).
    Si query contiene múltiples palabras, TODAS deben aparecer en nombre o bonus."""
    _load()
    query_lower = query.lower()
    # Split into terms for AND matching
    terms = [t.strip() for t in query_lower.split(",") if t.strip()]
    if not terms:
        terms = [query_lower]

    results = []
    for tid, data in _title_lookup.items():
        name_en = (data.get("name_en") or "").lower()
        name_es = (data.get("name_es") or "").lower()
        bonus = (data.get("bonus_text") or "").lower()
        searchable = f"{name_en} {name_es} {bonus}"
        if all(term in searchable for term in terms):
            results.append({"id": int(tid), **data})
            if len(results) >= limit:
                break
    return results


def resolve_item_ids(item_ids: list[int]) -> list[dict]:
    """Dado una lista de item_ids, devuelve sus nombres y datos."""
    _load()
    results = []
    for iid in item_ids:
        data = _item_lookup.get(str(iid))
        if data:
            results.append({"item_id": iid, **data})
        else:
            results.append({"item_id": iid, "name_en": f"Unknown ({iid})", "name_es": f"Desconocido ({iid})"})
    return results


WEAPON_TYPES = {7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 54, 60}
ARMOR_TYPES = {1, 2, 3, 4, 5, 6}  # head, chest, legs, gloves, feet, back

ITEM_TYPE_NAMES = {
    7: "Espada 1m", 8: "Espada 2m", 9: "Martillo", 10: "Martillo 2m",
    11: "Hacha", 12: "Hacha 2m", 13: "Arco", 14: "Arma de fuego",
    15: "Reliquia", 16: "Bastón", 17: "Escudo", 54: "Daga", 60: "Grimorio",
    1: "Cabeza", 2: "Pecho", 3: "Piernas", 4: "Guantes", 5: "Pies",
    6: "Espalda", 18: "Accesorio", 19: "Flecha", 20: "Bala", 21: "Mochila",
}


def filter_items(item_type: int = None, quality: int = None,
                 min_level: int = None, max_level: int = None,
                 name_query: str = None, only_weapons: bool = False,
                 only_armor: bool = False, class_name: str = None,
                 limit: int = 100) -> list[dict]:
    """Filtra items por tipo, calidad/color, rango de nivel, clase y/o nombre."""
    _load()
    class_ids = get_class_ids(class_name) if class_name else None
    results = []
    for item_id, data in _item_lookup.items():
        if only_weapons and data.get("item_type") not in WEAPON_TYPES:
            continue
        if only_armor and data.get("item_type") not in ARMOR_TYPES:
            continue
        if item_type is not None and data.get("item_type") != item_type:
            continue
        if class_ids:
            item_classes = data.get("class_ids", [])
            if not item_classes or not any(c in class_ids for c in item_classes):
                continue
        if quality is not None and data.get("quality") != quality:
            continue
        lvl = data.get("level")
        if min_level is not None and (lvl is None or lvl < min_level):
            continue
        if max_level is not None and (lvl is None or lvl > max_level):
            continue
        if name_query:
            name_en = (data.get("name_en") or "").lower()
            name_es = (data.get("name_es") or "").lower()
            if name_query.lower() not in name_en and name_query.lower() not in name_es:
                continue
        entry = {"item_id": int(item_id), **data}
        entry["type_name"] = ITEM_TYPE_NAMES.get(data.get("item_type"), "Otro")
        results.append(entry)
        if len(results) >= limit:
            break
    return results
