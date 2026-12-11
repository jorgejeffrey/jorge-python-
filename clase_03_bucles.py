# total_horas = 0
# for dia in range(1, 6):
#     dia = float(input(f" ingresa las horas estudiadas en el día {dia}:"))
#     total_horas += dia

# print(f" el total de horas estudiadas en los 5 días: {total_horas} horas")

pin_correcto = "1234"
intentos = 0
while True:
    pin_ingresado = (input(" ingresa tu pin:"))
    intentos += 1
    if pin_ingresado == pin_correcto:
        print(" pin correcto, puedes acceder a tu cuenta")
        break
    if intentos == 3:
        print(" pin bloqueado")
        break
