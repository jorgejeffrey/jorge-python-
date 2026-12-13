# perfil = {
#     "nombre": "Jorge",
#     "pais": "venezuela",
#     "horas_semanales": 6,
#     "tecnologias": ["Python", "Git"]
# }

# perfil["ingles"] = "Basico"
# perfil["tecnologias"].append("SQL")

# print(perfil["tecnologias"][0])

# for clave, valor in perfil.items():
#     print(f"{clave}: {valor}")
vacante = {"puesto": "python junior", "salario": 1200, "modalidad": "remoto"}
consulta = input(
    "ingresa el dato que deseas consultar (puesto, salario, modalidad): ").strip().lower()
resultado = vacante.get(consulta, "Dato no encontrado")
print(f"Resultado de la consulta: {resultado}")
