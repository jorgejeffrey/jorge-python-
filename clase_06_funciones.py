# def calcular_pago(horas, tarifa):
#     pago = horas * tarifa
#     return pago


# semana_1 = calcular_pago(20, 15)
# semana_2 = calcular_pago(25, 15)
# print(f"Pago semana 1: {semana_1}")
# print(f"Pago semana 2: {semana_2}")
# print(f"Pago total: {semana_1 + semana_2}")
def evaluar_postulante(experiencia, ingles):
    if experiencia >= 1 and ingles == "avanzado":
        return "Apto para vacante internacional"
    else:
        return "Ideal reforzar experiencia o inglés"


experiencia = int(input("Ingrese años de experiencia: "))
ingles = input(
    "Ingrese nivel de inglés (básico/intermedio/avanzado): ").strip().lower()
estado = evaluar_postulante(experiencia, ingles)
print(estado)
