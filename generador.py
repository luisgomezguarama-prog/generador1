import random

char = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"

longitud = int(input("Ingresa la longitud de tu contraseña: "))

contra_generada  = ''

for i in range(longitud):
    contra_generada += random.choice(char)

print("Contraseña Generada", contra_generada)


