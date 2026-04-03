from agent import run_agent

preguntas = [
    "¿Cuántos jugadores hay registrados en total?",
    "¿Cuáles son los 10 jugadores que más tiempo llevan sin conectarse?",
    "¿Cuántos jugadores se conectaron en las últimas 24 horas?",
    "Dame un resumen de actividad de la última semana",
]

for p in preguntas:
    print(f"\n{'='*60}")
    print(f"PREGUNTA: {p}")
    print(f"{'='*60}")
    respuesta = run_agent(p)
    print(respuesta)
