from machine import Pin, I2C

# Création d'un objet I2C sur le canal 1, SDA=GPIO14, SCL=GPIO15
i2c = I2C(1, sda=Pin(14), scl=Pin(15))

# Adresse de l'horloge RTC (DS3231 par exemple)
rtc_addr = 0x68

# Fonction pour convertir un nombre en BCD (Binary Coded Decimal) en décimal
def bcd_to_dec(bcd):
    # Le BCD stocke chaque chiffre dans 4 bits. Cette fonction convertit ça en nombre normal.
    return (bcd >> 4) * 10 + (bcd & 0x0F)

# On lit 7 octets à partir de l'adresse 0x00 du module RTC
data = i2c.readfrom_mem(rtc_addr, 0x00, 7)

# Chaque octet correspond à une partie de la date/heure en BCD
seconds = bcd_to_dec(data[0])  # secondes
minutes = bcd_to_dec(data[1])  # minutes
hours   = bcd_to_dec(data[2])  # heures
day     = bcd_to_dec(data[4])  # jour du mois
month   = bcd_to_dec(data[5])  # mois
year    = 2000 + bcd_to_dec(data[6])  # année (on ajoute 2000 car le RTC ne donne que les 2 derniers chiffres)

# Affichage de la date et de l'heure sous un format lisible
print(f"{hours:02d}:{minutes:02d}:{seconds:02d}  {day:02d}/{month:02d}/{year}")


