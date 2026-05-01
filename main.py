import random 
karakterler = "+-abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
sifre = ""
uzunluk = int(input("şifreniz ne kadar uzun olsun?"))
for i in range(uzunluk):
    sifre += random.choice(karakterler)

print("Şifreniz : ", sifre)
