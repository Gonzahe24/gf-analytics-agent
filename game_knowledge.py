"""
Base de conocimiento del juego Grand Fantasia.
Info que no está en la DB pero que los jugadores preguntan frecuentemente.
Se puede ir ampliando con el tiempo.
"""

GAME_KNOWLEDGE = {
    "heraldos": {
        "descripcion": "Los Heraldos son world bosses. Buscalos con lookup_game_data (category=monster, search_by=name, value=heraldo) para ver todos los que existen, su ubicación, nivel, HP y drops.",
    },
    "clases": {
        "descripcion": "Grand Fantasia tiene un sistema de clases con especializaciones.",
        "base": {
            "Guerrero": "Tanque/DPS cuerpo a cuerpo. Usa espadas, hachas y martillos.",
            "Cazador": "DPS a distancia. Usa arcos y armas de fuego.",
            "Mago": "DPS mágico. Usa bastones y grimorios.",
            "Sacerdote": "Healer/Support. Usa martillos y reliquias.",
        },
        "especializaciones": {
            "Guerrero": ["Berserker (DPS)", "Paladín (Tanque)", "Destructor (DPS 2H)", "Caballero Sagrado (Tanque/Support)"],
            "Cazador": ["Ranger (Arco)", "Asesino (Daga)", "Ojo de Águila (Arma fuego)", "Ninja (Sigilo)"],
            "Mago": ["Hechicero (DPS Fuego/Hielo)", "Brujo (DPS Oscuro)", "Sabio (Support)", "Nigromante (DoT)"],
            "Sacerdote": ["Clérigo (Heal)", "Monje (DPS/Heal)", "Cruzado (Tanque/Heal)", "Caballero de la Muerte (DPS oscuro)"],
        },
    },
    "sprites": {
        "descripcion": "Los Sprites (Elfos) son compañeros que ayudan en combate, crafteo y recolección.",
        "tipos": "Cada sprite tiene elemento, habilidades y personalidad. Se pueden equipar con armas y armaduras.",
        "niveles": "Nivel máximo 60. Suben de nivel con experiencia de combate o items.",
    },
    "dungeons": {
        "descripcion": "Instancias de grupo con dificultad variable.",
        "rangos": {
            "1-30": "Kaslow Underground, Sprite Temple",
            "31-50": "Jale Mines, Ancient Forest",
            "51-70": "Burning Rock, Illusion Castle",
            "71-90": "Lost Relic, Dragon's Lair",
            "91-100": "Abaddon, Final Trial",
        },
    },
    "economia": {
        "monedas": {
            "Oro (Gold)": "Moneda principal. Se obtiene vendiendo items, quests y drops.",
            "Cristales (AP)": "Moneda premium. Se compra con dinero real o eventos.",
        },
        "subastas": "El Auction House permite comprar/vender items entre jugadores. Se accede en ciudades principales.",
    },
    "pvp": {
        "battlefield": "Batallas 15v15 con objetivos. Se accede desde el menú de Battlefield. Recompensas: puntos PvP, títulos y equipo.",
        "arena": "Duelos 1v1 o 3v3. Rankings mensuales con premios.",
        "territorio": "Guerra entre familias por control de zonas. Semanal.",
    },
    "nivel_maximo": "El nivel máximo es 100. Después de nivel 100 existe el sistema de Rebirth (renacimiento) que permite reiniciar y obtener bonus permanentes.",
    "familias": "Las Familias (Guilds) pueden tener hasta 100 miembros. Tienen almacén compartido, árbol de familia, granja y sistema de logros.",
}


def search_knowledge(query: str) -> str:
    """Busca en la base de conocimiento del juego."""
    query_lower = query.lower()
    results = []

    for key, value in GAME_KNOWLEDGE.items():
        # Check if query matches the key
        if query_lower in key.lower():
            results.append(_format_knowledge(key, value))
            continue

        # Deep search in nested dicts
        if isinstance(value, dict):
            for subkey, subval in value.items():
                searchable = f"{subkey} {subval}" if isinstance(subval, str) else f"{subkey} {str(subval)}"
                if query_lower in searchable.lower():
                    results.append(_format_knowledge(key, value))
                    break

    if not results:
        return "No encontré información sobre eso en mi base de conocimiento. Podés consultar con un GS o GM del servidor."

    return "\n\n".join(results)


def _format_knowledge(key: str, value) -> str:
    """Formatea una entrada de conocimiento como texto legible."""
    if isinstance(value, str):
        return f"**{key}**: {value}"

    lines = [f"**{key.upper()}**"]
    for k, v in value.items():
        if isinstance(v, str):
            lines.append(f"- {k}: {v}")
        elif isinstance(v, dict):
            lines.append(f"  {k}:")
            for kk, vv in v.items():
                lines.append(f"    - {kk}: {vv}")
        elif isinstance(v, list):
            lines.append(f"  {k}:")
            for item in v:
                lines.append(f"    - {item}")
    return "\n".join(lines)
