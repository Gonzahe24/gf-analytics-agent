# About This Repository

[English](#english) | [Español](#español)

## English

### What is this?

This is a **fully functional** AI analytics agent for a Grand Fantasia MMORPG server. Unlike showcase repositories, this contains the complete working codebase — minus credentials and large scraped data files.

### What's included vs excluded?

* **Included**: All source code, templates, configuration examples, and the scraper
* **Excluded**: `.env` (API keys, database credentials), `game_data/` (131MB+ of scraped JSON files)
* The scraper can regenerate all game data files from the public gfmemories.com API

### Changelog

#### v1.0.0 — 2026-04-03

**Initial Release**

Core agent:
- Natural language query agent using Claude Haiku 4.5 with tool use (function calling)
- 7 tools: `query_database`, `describe_tables`, `lookup_game_data`, `filter_items`, `filter_monsters`, `game_knowledge`, integrated in an agentic loop
- MAX_TOOL_ROUNDS safety limit (6 rounds) to prevent runaway costs
- System prompt with scope restrictions (Grand Fantasia only), anti-injection rules, and read-only SQL enforcement

Database integration:
- PostgreSQL connection via psycopg2 with environment-based configuration
- Human-readable table catalog covering 149 game database tables
- On-demand schema inspection via `describe_tables` tool

Game data system:
- Playwright scraper for gfmemories.com REST API (items, monsters, titles)
- 25,592 items, 8,505 monsters, 846 titles scraped and indexed
- Item filtering by type (weapon/armor), quality/color (0-7), level range, class, and name
- Monster filtering by map/zone, level range, and name
- Title search with comma-separated AND-matching on bonus text
- Batch ID resolution for inventory/equipment display

Class system:
- 28+ class IDs mapped across 4 base classes and their specialization trees
- Text aliases in Spanish and English for flexible search
- Class-based item filtering (e.g., "Paladin armor level 50")

Web interface:
- Flask server with session-based conversation history
- Dark theme chat UI with purple accent, typing indicator, quick-action buttons
- Responsive design

Security:
- No hardcoded credentials (all via `.env`)
- Anti-prompt-injection rules in system prompt
- SQL injection prevention (SELECT-only enforcement)
- Scope restriction to Grand Fantasia topics only

---

## Español

### ¿Que es esto?

Este es un agente de analisis con IA **completamente funcional** para un servidor MMORPG de Grand Fantasia. A diferencia de repositorios showcase, contiene el codigo completo — sin credenciales ni archivos de datos grandes.

### ¿Que esta incluido y que no?

* **Incluido**: Todo el codigo fuente, templates, ejemplos de configuracion y el scraper
* **Excluido**: `.env` (API keys, credenciales de base de datos), `game_data/` (131MB+ de archivos JSON scrapeados)
* El scraper puede regenerar todos los archivos de datos desde la API publica de gfmemories.com

### Historial de Cambios

#### v1.0.0 — 2026-04-03

**Release Inicial**

Agente principal:
- Agente de consultas en lenguaje natural usando Claude Haiku 4.5 con tool use (function calling)
- 7 herramientas: `query_database`, `describe_tables`, `lookup_game_data`, `filter_items`, `filter_monsters`, `game_knowledge`, integradas en un loop agentico
- Limite de seguridad MAX_TOOL_ROUNDS (6 rondas) para prevenir gastos descontrolados
- System prompt con restricciones de alcance (solo Grand Fantasia), reglas anti-inyeccion y SQL solo lectura

Integracion con base de datos:
- Conexion PostgreSQL via psycopg2 con configuracion por variables de entorno
- Catalogo legible de 149 tablas de la base de datos del juego
- Inspeccion de esquema on-demand via herramienta `describe_tables`

Sistema de datos del juego:
- Scraper con Playwright para la API REST de gfmemories.com (items, monstruos, titulos)
- 25,592 items, 8,505 monstruos, 846 titulos scrapeados e indexados
- Filtrado de items por tipo (arma/armadura), calidad/color (0-7), rango de nivel, clase y nombre
- Filtrado de monstruos por mapa/zona, rango de nivel y nombre
- Busqueda de titulos con AND separado por comas en texto de bonus
- Resolucion batch de IDs para mostrar inventarios/equipamiento

Sistema de clases:
- 28+ class IDs mapeados en 4 clases base y sus arboles de especializacion
- Aliases de texto en español e ingles para busqueda flexible
- Filtrado de items por clase (ej: "armadura de Paladin nivel 50")

Interfaz web:
- Servidor Flask con historial de conversacion por sesion
- Chat con tema oscuro, acento violeta, indicador de escritura y botones de acciones rapidas
- Diseño responsivo

Seguridad:
- Sin credenciales hardcodeadas (todo via `.env`)
- Reglas anti-inyeccion de prompt en el system prompt
- Prevencion de SQL injection (solo SELECT permitido)
- Restriccion de alcance a temas de Grand Fantasia unicamente
