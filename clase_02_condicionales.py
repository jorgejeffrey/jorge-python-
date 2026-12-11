# edad = int(input(" ingresa tu edad:"))
# disponibilidad = input(
#     " ingresa tu disponibilidad de tiempo completo (si/no):")
# if edad < 18:
#     print(" debes ser mayor para postular")
# elif edad >= 18 and disponibilidad == "si":
#     print(" eres mayor de edad y tienes disponibilidad, puedes trabajar")
# else:
#     print(" puedes postular a vacantes part time o freelance")

horas_semana = float(input(" cuantas horas estudias a la semana:"))
nivel = input(" ingresa tu nivel de ingles (basico/intermedio/avanzado):")
if horas_semana >= 6 and (nivel == "avanzado" or nivel == "intermedio"):
    print(" excelente ritmo para trabajar remoto o internacional")
elif horas_semana >= 6 and nivel == "basico":
    print(" buen ritmo , te conviene sumar ingles tecnico para mejorar tus oportunidades")
else:
    print("intenar aumentar tus horas de estudio y mejorar tu nivel de ingles para acceder a mejores oportunidades")
