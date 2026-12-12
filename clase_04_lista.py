# habilidades = ["Python", "Git", "GitHub"]   # Plural: toda la lista
# habilidades.append("VS Code")
# habilidades.append("SQL")

# for habilidad in habilidades:               # Singular: cada elemento uno por uno
#     print(f"- {habilidad}")

# # Sigue valiendo 5, la lista está intacta
# print(len(habilidades))

tareas = []
while True:
    tarea = input("ingresa una tarea (o 'fin' para terminar): ")
    if tarea.lower().lower() == "fin":
        break
    tareas.append(tarea)

for numero, tarea in enumerate(tareas, start=1):
    print(f"Tarea {numero}: {tarea}")
print(f"Total de tareas: {len(tareas)}")
