# GF Analytics Agent — AI-Powered Game Database Assistant

[English](#english) | [Español](#español)

---

## English

### Overview

Natural language analytics agent for a Grand Fantasia MMORPG server. Ask questions in plain Spanish about players, items, monsters, economy, PvP stats, and more — the agent translates your question into SQL queries and game data lookups, then returns a formatted answer.

Built with the Anthropic Claude API (tool use / function calling), Flask, and PostgreSQL. The agent decides which tools to call, executes them, interprets the results, and responds conversationally.

> **Note**: This project requires a live PostgreSQL game database and an Anthropic API key to function. It cannot run as a standalone demo.

### Features

| Category | Description |
|---|---|
| **Natural Language Queries** | Ask questions in Spanish, get formatted answers from the game database |
| **7 AI Tools** | SQL queries, item/monster/title lookup, filtered search, game knowledge base |
| **Game Data Scraper** | Playwright-based scraper for gfmemories.com API (25K+ items, 8K+ monsters, 800+ titles) |
| **Smart Filtering** | Filter items by type, quality/color, level, class; filter monsters by map and level range |
| **Title Search** | AND-matching on bonus stats (e.g., "P-ATK, %" finds all titles with physical attack percentage) |
| **Class System** | Full class mapping with 28+ class IDs, aliases, and specialization trees |
| **Security** | Anti-injection rules, scope restrictions, read-only SQL, prompt hardening |
| **Dark Theme UI** | Responsive chat interface with quick-action buttons |

### Architecture

```
User (Browser)
    |
    | HTTP POST /ask
    v
Flask Web Server (app.py)
    |
    v
Claude AI Agent (agent.py) ←──── System Prompt + Tool Definitions
    |
    |── Tool: query_database ──────→ PostgreSQL (game DB)
    |── Tool: describe_tables ─────→ PostgreSQL (schema inspection)
    |── Tool: lookup_game_data ────→ Scraped JSON files (items, monsters, titles)
    |── Tool: filter_items ────────→ In-memory item filtering (type, quality, level, class)
    |── Tool: filter_monsters ─────→ In-memory monster filtering (map, level)
    |── Tool: game_knowledge ──────→ Static knowledge base (mechanics, classes, events)
    |
    v
Formatted response → User
```

### Technologies

| Category | Technology |
|---|---|
| Language | Python 3 |
| AI | Anthropic Claude API (Haiku 4.5) with tool use |
| Web Framework | Flask |
| Database | PostgreSQL via psycopg2 |
| Scraper | Playwright (async, Chromium) |
| Frontend | Vanilla HTML/CSS/JS, dark theme |
| Config | python-dotenv |

### Setup

1. Clone the repository
2. Create a virtual environment and install dependencies:
   ```bash
   python -m venv venv
   source venv/bin/activate  # Linux/Mac
   venv\Scripts\activate     # Windows
   pip install -r requirements.txt
   ```
3. Copy `.env.example` to `.env` and fill in your credentials:
   ```bash
   cp .env.example .env
   ```
4. (Optional) Run the scraper to populate game data:
   ```bash
   pip install playwright
   playwright install chromium
   python scraper.py
   ```
5. Start the server:
   ```bash
   python app.py
   ```
6. Open `http://localhost:5000` in your browser

### Game Data

The scraper (`scraper.py`) fetches data from the gfmemories.com API:

| Data | Count | Description |
|---|---|---|
| Items | 25,592 | Weapons, armor, accessories, consumables with stats and class requirements |
| Monsters | 8,505 | Mobs, bosses, heralds with locations, HP, drops |
| Titles | 846 | Achievement titles with bonus stats |

Scraped data is stored in `game_data/` as JSON lookup files (not included in the repo due to size).

### Project Structure

| File | Description |
|---|---|
| `agent.py` | Main agent loop with tool definitions and handlers |
| `app.py` | Flask web server with chat API |
| `db.py` | PostgreSQL connection and query execution |
| `game_lookup.py` | Item, monster, and title lookup/search/filter functions |
| `game_knowledge.py` | Static game knowledge base (classes, dungeons, PvP, economy) |
| `game_data_summary.py` | Metadata about scraped data for the system prompt |
| `table_catalog.py` | Human-readable database table catalog (149 tables) |
| `class_mapping.py` | Class ID mapping with aliases and specialization trees |
| `scraper.py` | Playwright scraper for gfmemories.com |
| `templates/chat.html` | Dark theme chat UI |

---

## Español

### Descripcion General

Agente de analisis con lenguaje natural para un servidor MMORPG de Grand Fantasia. Hace preguntas en español sobre jugadores, items, monstruos, economia, PvP, y mas — el agente traduce tu pregunta a consultas SQL y busquedas en datos del juego, y devuelve una respuesta formateada.

Construido con la API de Claude de Anthropic (tool use / function calling), Flask y PostgreSQL. El agente decide que herramientas llamar, las ejecuta, interpreta los resultados y responde de forma conversacional.

> **Nota**: Este proyecto requiere una base de datos PostgreSQL del juego y una API key de Anthropic para funcionar. No puede ejecutarse como demo standalone.

### Caracteristicas

| Categoria | Descripcion |
|---|---|
| **Consultas en Lenguaje Natural** | Pregunta en español, obtene respuestas formateadas de la base de datos |
| **7 Herramientas IA** | Consultas SQL, busqueda de items/monstruos/titulos, filtros, base de conocimiento |
| **Scraper de Datos** | Scraper con Playwright para la API de gfmemories.com (25K+ items, 8K+ monstruos, 800+ titulos) |
| **Filtrado Inteligente** | Filtrar items por tipo, calidad/color, nivel, clase; filtrar monstruos por mapa y nivel |
| **Busqueda de Titulos** | Busqueda AND en stats de bonus (ej: "P-ATK, %" encuentra titulos con ataque fisico porcentual) |
| **Sistema de Clases** | Mapeo completo con 28+ class IDs, aliases y arboles de especializacion |
| **Seguridad** | Reglas anti-inyeccion, restriccion de alcance, SQL solo lectura, prompt hardening |
| **UI Tema Oscuro** | Chat responsivo con botones de acciones rapidas |

### Tecnologias

| Categoria | Tecnologia |
|---|---|
| Lenguaje | Python 3 |
| IA | API de Claude de Anthropic (Haiku 4.5) con tool use |
| Framework Web | Flask |
| Base de Datos | PostgreSQL via psycopg2 |
| Scraper | Playwright (async, Chromium) |
| Frontend | HTML/CSS/JS vanilla, tema oscuro |
| Config | python-dotenv |

### Como Funciona

1. El usuario escribe una pregunta en el chat (ej: "¿Que espadas amarillas de nivel 50 hay?")
2. Flask envia la pregunta al agente de Claude
3. Claude analiza la pregunta y decide que herramientas usar
4. El agente ejecuta las herramientas (SQL, busqueda de items, filtros, etc.)
5. Claude interpreta los resultados y genera una respuesta formateada
6. La respuesta se muestra en el chat con formato legible

### Aviso Legal

Este codigo se proporciona unicamente con fines educativos y de portafolio. Demuestra integracion de IA con bases de datos de juego, web scraping, y desarrollo de agentes con tool use.
