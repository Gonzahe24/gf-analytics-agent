"""
Catálogo de tablas de la DB gf_gs con resúmenes para el system prompt.
Generado analizando las 149 tablas del servidor Grand Fantasia.
"""

TABLE_CATALOG = """
=== JUGADORES Y CUENTAS ===
player_characters (5828): Tabla PRINCIPAL de personajes. Tiene nombre, nivel, clase, raza, género, oro, cristales, HP/MP, XP, familia, posición (node_id,x,y,z), login_time, create_time, deleted_time, reputación, rango PvP, lover_id, rebirth, ban_reason, etc.
player_characters_setting (5829): Configuración del cliente por jugador (opciones, elfpick)
player_characters_achievement / player_characters_achievement1 / player_characters_achievement2 (143K/100K/43K): Logros desbloqueados por jugador (achievement_id, point)
player_achievement_rank / player_achievement_rank_old: Rankings de logros por jugador con desglose por categoría
player_appellation (32K): Títulos/apellidos obtenidos por jugadores
player_enchants (15K): Buffs/encantamientos activos en jugadores (effect_id, rest_time, stack_count)
player_spells (283K): Habilidades aprendidas por jugador (spellmaster_id, spell_order)
player_spellcards (23K): Cartas de hechizo equipadas
player_mail (21K): Correo del juego (sender, receiver, título, contenido, items, oro, fecha)
player_enter_limit_node: Límites de entrada a dungeons por jugador
player_reset_time: Cooldowns de reset por jugador
player_free_ticket: Tickets gratuitos por cuenta
player_luckystar: Lotería por jugador
player_family_transform: Transferencias de familia pendientes
account_shared (3314): Datos compartidos por cuenta (entradas a beasts tower, rainbow road)
victory_declaration (5827): Declaraciones de victoria por jugador

=== INVENTARIO Y ITEMS ===
bags (34K): Items en la bolsa/mochila del personaje (item_id, durability, maker, strengthen, embedded gems, bind, etc.)
inventory / inventory1 / inventory2 (291K/164K/127K): Inventario principal de items. Versiones 0/1/2 del esquema
equipment / equipment1 / equipment2 (67K/36K/31K): Items equipados en el personaje
storage / storage1 / storage2 (65K/45K/20K): Almacén personal (banco) del jugador
collection (254K): Colección de items por cuenta
mailitem (3K): Items adjuntos en correos

=== ELFOS (SPRITES/MASCOTAS) ===
elf / elf1 / elf2 (12K/7K/6K): Elfos/sprites del jugador. Nombre, nivel, XP, familiar, mood, energy, skills, equipment slots, work_type, mini-juegos, combos
elf_container / elf_container1 / elf_container2 (30K/17K/13K): Items que llevan los elfos
elf_shortcut_menu (5827): Atajos de elfo por jugador
elf_skills (5827): Skills del sistema de elfos
elfinventory (104K): Inventario de elfos
elftablet / elftablet_combo: Tableta de elfos y combos
elf_temple_team: Equipos para templo de elfos

=== FAMILIAS (GUILDS/CLANES) ===
family (201): Guilds/clanes. Nombre, líder, nivel, bandera, uniforme, exploit, XP, privilegios, tree_level, treasury
family_cadre_members (468): Rangos y títulos de miembros
family_achievement / family_achievement_log (1241/7083): Logros de familia y su historial
family_achievement_rank / family_achievement_rank_old: Rankings de familias por logros
family_battle_championship (32): Campeonatos de batalla entre familias
family_battle_data (4): Datos de territorios de guerra
family_battle_rank / family_battle_rank_old: Rankings de batallas
family_battle_registration / family_battle_forbidden: Inscripciones y prohibiciones de batallas
family_msgboard (56): Tablón de mensajes de la familia
family_storage (405): Almacén compartido de la familia
family_storage_log (699): Log de uso del almacén
family_crop / family_crop_enchants / family_farm: Sistema de granja familiar
family_tree: Árbol de familia completado

=== SUBASTA (AUCTION HOUSE) ===
auction (249): Items en subasta activa (seller_id, item_id, precio, duración, nivel, calidad)
auction_view_by_*: Vistas ordenadas de la subasta (por precio, nivel, calidad, fecha). Son vistas, usar "auction" directamente.

=== PVP Y BATALLAS ===
battlefield_career (5827): Estadísticas PvP de carrera (wins, losses, MVP, kills, deaths, highest scores)
battlefield_month / battlefield_month_old: Rankings PvP mensuales
ranking_pvp (334): Ranking PvP con puntos, sanciones y warnings
fightking (87): Rey de la pelea - jugadores con oro apostado
server_fightking: Estado global del sistema fight king

=== MISIONES ===
final_mission_state1 / final_mission_state2 / final_mission_state_v2 (566K/407K/973K): Estado de misiones principales por jugador
personal_mission_states (12K): Misiones personales
recommended_events / recommended_events_old (106K): Eventos recomendados/diarios

=== SOCIAL ===
friends (66K): Lista de amigos (player_id, friend_id, friend_type, hello)
lover (1096): Parejas del juego (coins, punto, married, mood)
students (948): Sistema mentor-estudiante
mentorship (5755): Datos de mentoría (mentor_rank, points, daily_challenge)

=== ISLAS (PLAYER HOUSING) ===
isle (183): Islas de jugadores. Nombre, nivel, XP, estilo, visitas, grade
isle_achievement_rank / isle_achievement_rank_old: Rankings de islas
isle_altar (436): Altares con elfos en islas
isle_equipment (59): Equipamiento/decoración de islas
isle_blacklist / isle_crop / isle_crop_enchants / isle_elf_works / isle_farm / isle_record / isle_statue / isle_storage: Subsistemas de islas

=== PRESTIGIO Y PROGRESIÓN ===
prestige (25K): Niveles de prestigio por jugador (prestige_id, level, exp)
advanced_ability (7202): Habilidades avanzadas (player_id, effect_id, point)
shortcut_menu (59K): Barras de atajos del jugador (12 slots × páginas)
new_shortcut_menu (3464): Menú de atajos nuevo (24 slots)
transport (37K): Puntos de transporte desbloqueados por jugador

=== CARRERAS ===
race_team (7): Equipos de carrera
race_team_member (9): Miembros de equipos
race_rank / race_rank_old / race_record / race_team_rank / race_team_rank_old / race_team_record / race_team_request: Rankings y records de carreras

=== ECONOMÍA Y LOGS ===
gold_log (163): Log diario de oro (increase, decrease, distribución por rangos)
item_exchange_group_stock / item_exchange_stock: Stock de intercambio de items

=== SERVIDOR Y SISTEMA ===
configuration (1): Versión del esquema, world_start_time, mission_version
serverstatus (7): Estado de servidores (IP, puertos, last_start_time, timers)
global_variables (2): Variables globales del servidor
reset_time (3): Tiempos de reset del servidor
server_lucky_bar / server_luckystar / server_luckystar_log: Sistemas de lotería del servidor
server_shutdown: Log de apagados
territory_war (6): Guerra de territorios (qué familia controla qué zona)

=== MODERACIÓN ===
auto_banchar_record (0): Bans automáticos (player_id, start/end, reason, message)
illplugininfo (0): Detección de plugins ilegales/cheats

=== OTROS ===
beasts_tower / beasts_tower_members / _old: Torre de bestias (PvE grupal)
daily_awards: Premios de login diario
midnight_limit: Límites nocturnos
old_player_enchants: Encantamientos legacy
spell_storage: Almacén de hechizos
statistics_monster / statistics_player: Estadísticas agregadas (vacías)
statues_scenes (30): Estatuas en escenas (top players mostrados en el mundo)
sys_mail_queue / sys_mail_queue_new: Cola de correo del sistema
rank_award_mail_queue: Cola de premios por ranking
temple_challenge_node_enter_count: Entradas al templo
vip / vip_card: Sistema VIP (vacío)
"""
