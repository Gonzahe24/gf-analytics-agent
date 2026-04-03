import os
import json
from anthropic import Anthropic
from db import execute_query, get_table_schemas
from dotenv import load_dotenv

load_dotenv()

client = Anthropic()

# Cargar esquemas una vez al inicio
DB_SCHEMA = get_table_schemas()

# Herramientas disponibles para Claude
TOOLS = [
    {
        "name": "query_database",
        "description": (
            "Ejecuta una consulta SQL SELECT de solo lectura contra la base "
            "de datos PostgreSQL del servidor MMORPG. Usa esto para obtener "
            "información sobre jugadores, personajes, conexiones, items, etc. "
            "Solo SELECT está permitido — no INSERT, UPDATE, DELETE."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "sql": {
                    "type": "string",
                    "description": "Consulta SQL SELECT a ejecutar",
                },
                "reason": {
                    "type": "string",
                    "description": "Explicación breve de qué busca esta query",
                },
            },
            "required": ["sql", "reason"],
        },
    }
]

SYSTEM_PROMPT = f"""Sos un asistente de análisis de datos para un servidor MMORPG (Grand Fantasia).
Tenés acceso a la base de datos PostgreSQL del servidor mediante la herramienta query_database.

REGLAS:
- Solo podés ejecutar consultas SELECT (solo lectura)
- Siempre usá LIMIT para no traer demasiados datos (máximo 100 filas)
- Respondé en español
- Cuando muestres datos, formateálos de forma clara (tablas, listas, etc.)
- Si no sabés qué tabla usar, primero consultá el esquema
- Sé conciso pero informativo
- Si una query falla, intentá corregirla y volver a ejecutar

ESQUEMA DE LA BASE DE DATOS:
{DB_SCHEMA}
"""


def run_agent(user_message: str, conversation: list = None) -> str:
    """
    Ejecuta el agente con tool use loop.

    1. Manda el mensaje del usuario a Claude con las tools disponibles
    2. Si Claude quiere usar una tool, la ejecutamos y le mandamos el resultado
    3. Repetimos hasta que Claude responda con texto final
    """
    if conversation is None:
        conversation = []

    conversation.append({"role": "user", "content": user_message})

    while True:
        response = client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=4096,
            system=SYSTEM_PROMPT,
            tools=TOOLS,
            messages=conversation,
        )

        conversation.append({"role": "assistant", "content": response.content})

        if response.stop_reason == "end_turn":
            text_parts = [
                block.text for block in response.content if block.type == "text"
            ]
            return "\n".join(text_parts)

        if response.stop_reason == "tool_use":
            tool_results = []

            for block in response.content:
                if block.type == "tool_use":
                    if block.name == "query_database":
                        sql = block.input.get("sql", "")

                        # Validar que sea SELECT
                        if not sql.strip().upper().startswith("SELECT"):
                            result = "ERROR: Solo se permiten consultas SELECT"
                        else:
                            try:
                                rows = execute_query(sql)
                                result = json.dumps(
                                    rows, default=str, ensure_ascii=False
                                )
                            except Exception as e:
                                result = f"ERROR: {str(e)}"

                        tool_results.append(
                            {
                                "type": "tool_result",
                                "tool_use_id": block.id,
                                "content": result,
                            }
                        )

            conversation.append({"role": "user", "content": tool_results})
        else:
            return "Error: respuesta inesperada del modelo"
